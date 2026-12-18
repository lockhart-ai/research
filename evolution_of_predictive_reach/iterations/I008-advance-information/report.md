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

Revised after the independent review (`review.md`, commit 7a67267), whose
verdicts are accepted. Numbers marked *(review)* are the reviewer's, from
scripts and outputs under `review/`; I did not produce them. The one point on
which I differ is in "Response to review" at the end.

Terms. A *jump* s is the number of regions by which the feed pattern is
rotated at every switch; the level a region will have next is then found now
s regions away. A *history* is one run of the model with its own pattern and
noise. A *fork* is a saved state of a history at a switch instant; an *arm*
is a continuation from a fork that differs from the others only in the jump
used from then on. *Near arms* use a jump of +1 or -1, *far arms* +3 or -3.
Under a jump of one region each region has one neighbour that *runs ahead*
of it (it holds now the level this region will have next, and held one
interval ago the level this region has now) and one that *runs behind* (it
holds now the level this region had before). The *ahead-side edge* of a
region is its 10 length units next to the neighbour that runs ahead; the
*behind-side edge* is the 10 length units next to the neighbour that runs
behind. (The first version of this report, the pre-registration and the
output files call them the advance edge and the retrospective edge. Those
names are withdrawn: they say what the edges were hoped to test and not what
they are.) Percentages are per history, of the reference named; brackets are
95% Student-t intervals over 12 histories unless marked Bonferroni.

## Short answer

1. **M01 as built shows no response that begins before a change, to a
   stated limit.** The only form a cue can take in M01 is a neighbouring
   region that already holds a high level. Such a neighbour does not raise
   the pulse count at the facing edge of a low region; it lowers it, by 2.7%
   of the edge count [-5.3, -0.2] *(review)*. Nothing is pre-positioned.
2. **Whether the relation between a region's next level and its neighbour's
   present level has value for persistence is not decided by the registered
   test.** Whole-ring pulse count, near arms minus far arms: +1.9%
   [-0.6, +4.4]; Bonferroni [-1.3, +5.1]. No effect was detected at the
   registered resolution, which is poor: the test had 13% power against a
   true effect of 1% *(review)*. The reviewer's exploratory estimate, adjusted
   for the arms' sequences of levels, is +2.7% [+0.8, +4.5].
3. **Where pulses stand differs by 26%** [22, 31] between the two edges of a
   region in the near arms (Bonferroni [20, 32]; 12 of 12 histories). The
   number stands. The reading registered for it, that it would show a value
   of advance information, does not. It is a trace of the pattern's past
   motion: the same asymmetry appears in far arms, where no neighbour
   announces anything, wherever a neighbour happened to run ahead for a few
   intervals *(review)*.
4. **The design as pre-registered failed its second calibration**
   (-3.0% [-4.6, -1.4]) and its contrasts are not read. The failure is a
   finding about the model: the number of pulses a region carries depends on
   the sequence of levels it has held over several switch intervals, and an
   arm that reverses the history's jump hands every region its own past
   sequence back.
5. **A second stage** (histories under a jump of +7), registered in an
   addendum before its runs, passed its calibrations. It is a registered
   test of an amended design, chosen after part of the first stage had been
   seen, and it covers contrasts 1 and 2 only.
6. **Contrast 3 is first-stage data and is the reversal effect**: arm +1
   minus arm -1 in histories under +1, -3.3% [-5.3, -1.4]. It is not a
   second-stage result and it says nothing about acquired use.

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

**Tests** (`models/M01-rd-spots/test_rd1d.py`, all pass; confirmed
independently by the review):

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
  arm.

In every arm with the history's own jump whose end falls on a later fork,
the final fields were compared bit for bit with the history's saved state:
216 of 216 identical.

**The zone measure** (added after the review). It was in the iteration's
`analysis/extract.py` with no test against a known answer. It is now
`lib/zones.py`, with `lib/test_zones.py`: runs placed by hand land in the
zones worked out by hand, including a run that wraps the origin and one that
crosses a boundary; reflecting the ring exchanges the two edges; runs placed
uniformly at random give no asymmetry and fill the zones in proportion to
their widths; runs placed in the low-x half of regions give the asymmetry
computed by hand; field sums over zones add up. One history of each stage
(H1 0, H7 0) regenerated with the library version is identical to the stored
file in every array. The known zero at the level of the dynamics is the
reviewer's: 16 histories under the unstructured switching drive give a
low-x minus high-x edge count of -1.0% [-7.6, +5.7] of the edge count, so no
bias is detected, to 6.7% *(review, R6)*. The scatter between histories in
that run is 12.5%: pulse arrangements keep a left-right imbalance for a long
time, which is why every interval on an edge asymmetry here is wide.

## Result

Scripts: `runs/run.py` (campaign), `analysis/analyse.py` (calibrations,
contrasts, registered secondary quantities; `analysis/out/` for the first
stage, `analysis/out_stage2/` for the second), `analysis/describe.py`
(where pulses stand), `analysis/posthoc.py` (post hoc tables),
`theory/I008_lag_model.py` (the reduced calculation). `run_all.sh`
regenerates everything of mine. Stored outputs: 36 files, 11 MB.

The far arms' ring holds 38.7 pulses on average in the second stage: 16.0
in the 32 low-x edge zones, 16.9 in the high-x edge zones, 5.9 in the
middles (`zone_means_far_arms` in `results.json`; the first version of this
report gave 16.4 for both edges, which is their mean).

### First stage: calibration 2 failed

Twelve histories under +3 (H3) and twelve under +1 (H1), eight forks each,
arms +1, -1, +3, -3, +5, window (100, 800].

| Calibration (H3 histories) | Estimate | 95% interval | Positive | Rule |
| --- | --- | --- | --- | --- |
| 1. arm +1 minus arm -1 | -0.92% | [-2.44, +0.59] | 6 of 12 | passes |
| 2. arm +3 minus arm -3 | **-2.99%** | **[-4.58, -1.39]** | 1 of 12 | **fails** |
| 3. arm +3 minus arm +5 | -2.75% | [-7.05, +1.54] | 4 of 12 | passes |
| edge zero (mirror of contrast 2 in arms +3, -3) | -0.47% | [-5.10, +4.16] | 6 of 12 | passes |

By the registered rule nothing is read from this design. Its contrasts are
shown so that a reader can see them, and nothing is concluded from them:

| First stage, **not read: calibration failed** | Estimate | 95% interval |
| --- | --- | --- |
| contrast 1 | +3.64% | [+1.53, +5.76] |
| contrast 2 | +27.46% | [+24.12, +30.80] |
| contrast 3 | -3.34% | [-5.33, -1.35] |

**Why it failed.** The review's argument (I002's) for calibrations 1 and 2
is that the two arms are mirror images in law. That holds for the feed after
the fork and not for the fields at the fork. In a history under +3 the
levels a region held earlier lie 3, 6, 9, ... regions towards high x; arm -3
moves the pattern back along that line and returns each region, interval by
interval, to the levels it held before the fork. The sequence of levels at
every point then reads the same backwards as forwards about the fork, which
lengthens runs of equal levels. Arm +3 gives each region levels it never
held.

**The explanation tested directly** *(review; S4, R4 and
`review/out/s4_sequences.txt`)*. Three tests, all the reviewer's.

1. *Each region's own sequence of levels predicts the failure.* A table of
   the mean pulse count of a region by its levels in the present and the
   five preceding intervals, fitted on the H7 histories only and applied to
   the others:

   | Quantity | Observed | Predicted from each region's own sequence |
   | --- | --- | --- |
   | First stage, calibration 2 | -2.99% [-4.58, -1.39] | **-3.08%** [-3.60, -2.56] |
   | its first four 100-unit bins | -6.4, -12.0, -7.9, -1.0 | -7.0, -11.8, -7.4, -1.5 |
   | First stage, calibration 1 | -0.92% [-2.44, +0.59] | -0.57% [-1.12, -0.03] |
   | Contrast 3 (H1, arm +1 minus arm -1) | -3.34% [-5.33, -1.35] | -2.76% [-3.53, -1.98] |
   | its first four bins | -7.3, -12.6, -7.5, -1.0 | -7.4, -11.6, -7.2, -1.1 |

2. *Timing.* Calibration 1 of the first stage is off zero in its third and
   fourth intervals (-3.7% [-5.4, -2.1], -3.1% [-4.7, -1.6]) and nowhere
   else, which is where the ring arithmetic puts arm -1's first return to
   an earlier level.
3. *A mirrored run.* Twelve fresh histories under a jump of -3: the favoured
   arm turns round. Arm +3 minus arm -3 is +1.66% [-1.59, +4.92] over the
   window (undecided on the window by the reviewer's own rule); continuing
   minus reversing in the first three intervals is -6.6%, -9.6%, -5.4%,
   against -6.4, -12.0, -7.9 in H3. A difference between +3 and -3 as such
   is rejected at 2.8 standard errors.

**What it implies, plainly.** The number of pulses a region carries depends
on the sequence of levels it has held over several switch intervals, and
not only on its present level or its last few hundred time units summarised
by one rise time. From the reviewer's table (H7): a region that has been
high for 1, 2, 3, 4, 5, 6 or more intervals holds 0.85, 1.49, 1.89, 2.27,
2.85, 3.25 pulses; one that has been low holds 1.39, 0.84, 0.75, 0.70, 0.64,
0.54. The count is still rising after 500 time units at one level. Any
comparison between arms that give regions different sequences of levels
across the fork, mirror arms from a history with a direction included, is a
comparison of those sequences first.

### Second stage: what it is, and its calibrations

Registered in `prereg_addendum.md` (commit 62496fd) before the first
stage's calibrations were computed and before any second-stage run. Twelve
fresh histories under +7 (H7), pattern balanced for jumps 1, 3 and 7, arms
+1, -1, +3, -3, +7.

**Standing.** It is a pre-registered test, on fresh data, of a design that
was amended after part of the first stage had been seen (the arm means of
one H3 and one H1 history, and the pilot). Rules, code and configuration
were fixed before its data existed. It is a registered test for **contrasts
1 and 2 only**. Contrast 3 is computed from the first stage's H1 histories
and is not part of it.

The addendum says that under +7 no arm returns a region to a level it held
within the 700 time units before. That is false: it ignores the wrap of the
ring (3 = 7 x 5 mod 32). Arm -3 gives every region, in its first interval,
the level it held 500 time units before the fork; arms -1, +1 and +3 make
their first return after 700 time units (table of returns in
`analysis/out_stage2/posthoc.md`; a dated note stands beneath the addendum).
The consequence is not detectable: the calibrations by bin show nothing, and
the reviewer's sequence table predicts +0.15%, -0.27% and -0.61% for them.

| Calibration (H7 histories) | Estimate | 95% interval | Positive | Rule | What it could have missed |
| --- | --- | --- | --- | --- | --- |
| 1. arm +1 minus arm -1 | +0.06% | [-0.97, +1.08] | 8 of 12 | passes | 1.0% |
| 2. arm +3 minus arm -3 | +0.29% | [-1.55, +2.14] | 6 of 12 | passes | 1.8% |
| 3. arm +3 minus arm +7 (75 against 175 length units) | +0.50% | [-3.55, +4.55] | 8 of 12 | passes | 4.1% |
| edge zero (mirror of contrast 2 in arms +3, -3) | +3.50% | [-0.60, +7.59] | 9 of 12 | passes | 4.1%, about an expected value that is not zero |

- **Calibration 3 resolves only 4%.** It passes, and it cannot show that 75
  length units is far: a difference between far and farther below 4% of the
  pulse count would not have been seen. It is the weak calibration because
  its two arms give regions different sequences of levels; mirror arms share
  their sequence statistics (standard deviation between histories 6.3% for
  +3 against +7, 2.9% for +3 against -3, 1.6% for +1 against -1;
  `posthoc.md`).
- **The edge zero does not have zero as its expected value.** History by
  history it follows the number of unequal pairs of the pattern at
  separation 4, which the pattern law leaves unbalanced (about 19 of 32):
  slope +1.7% per pair (standard error 0.5), r = +0.77 in H7, and +1.3
  (0.3), r = +0.77 in H3 *(review, S5)*. Under a jump of 3, separation 4 ties
  a region's level to its neighbour's one interval earlier or later, weakly
  and with the sign of a reversed near arm. It passed because it resolves
  4%. Contrast 2 is a difference within the near arms and is not touched.
  Its two parts against the far arms use the mean of arms +3 and -3; the
  reviewer puts any shift in them from this source at about two percentage
  points.

### Second stage: the two registered contrasts

| Contrast | Estimate | 95% interval | Bonferroni interval (98.33%) | Positive | Verdict |
| --- | --- | --- | --- | --- | --- |
| 1. Near arms minus far arms, whole-ring pulse count | +1.87% | [-0.63, +4.38] | [-1.33, +5.08] | 9 of 12 | includes zero |
| 2. Ahead-side edge minus behind-side edge, pulse count, per cent of one edge type's count in the far arms | **+26.2%** | [+21.5, +30.9] | **[+20.2, +32.3]** | 12 of 12 | excludes zero |

The Bonferroni level is the registered one, for three contrasts; with two
fresh contrasts it is conservative. The reviewer's bootstrap and sign-flip
tests agree with every interval here.

### The whole-ring contrast: not detected, at low power

- **No effect was detected at the registered resolution**; an effect of up
  to 5% is not excluded.
- **Power** *(review)*. The standard deviation between histories is 3.94%.
  At the 95% level the test had 13% power against a true effect of 1%, 36%
  against 2% and 84% against the reduced calculation's 3.7%; at the
  Bonferroni level 5%, 20% and 67%. In this design 62 histories would be
  needed for a 95% half-width of 1%, and 124 for 80% power against a true
  1%. The result does not separate zero from the prediction it was meant to
  test.
- **One history carries half the estimate** *(review)*. History 5 gives
  +11.4%; without it the estimate is +1.0% [-0.8, +2.8]; the median is +1.5%.
- **The scatter is the arms' sequences of levels.** The reviewer's sequence
  table predicts each history's contrast with a correlation of +0.68, and
  predicts a bias of -0.8% [-2.2, +0.6] against the near arms from the
  sequences alone (my reduced calculation gave -0.4% for the same thing).
- **The reviewer's adjusted estimate, exploratory and theirs** *(S6)*.
  Subtracting what the sequence table (fitted on H3, six intervals; the rule
  they stated first) predicts for each arm: **+2.67% [+0.81, +4.54]**,
  Bonferroni [+0.29, +5.06]; other tables +2.6 to +2.9; a four-interval
  table +2.3% [-0.2, +4.8]; without history 5, +2.0% [+0.7, +3.4]; the
  calibrations adjusted the same way stay at zero. It is a post hoc estimate
  under a fitted model, made after my tables had been seen, and it needs a
  registered confirmation. The reviewer's fair statement, which I adopt:
  the number of pulses probably is higher in the near arms, by about 1 to 3
  per cent, and the registered test could not show it.
- **If there is such a gain it arises after the switch** *(review, S7)*. At
  a fork of an H7 history the fields are the same in every arm and were not
  prepared for any. The near arms are ahead already in the first 100 time
  units (+1.2% [+0.6, +1.7], adjusted): a region whose new level its
  neighbour has just held is next to fields that fit that level.
- My first version said that the relation "was shown to matter for position
  and not for number", and candidate C1 turned that into an absence. **That
  is withdrawn.** A null of this power is not an absence.

Secondary and unadjusted, from the same runs and moving with the count, so
one piece of evidence and not four: near minus far arms for the integral of
the autocatalyst +2.6% [+0.4, +4.8], for consumption +2.6% [+0.3, +4.9],
lineage survival +0.020 [+0.001, +0.039] to 200 and +0.028 [+0.010, +0.046]
to 400 (far arms: 0.80 and 0.71).

### The edge contrast: the number stands, the registered reading does not

**The number.** In the near arms the ahead-side edges hold 26.2% more pulses
than the behind-side edges. Against the same zones of the far arms the
ahead-side edge has **+16.8%** [+12.3, +21.2], the behind-side edge
**-9.5%** [-11.6, -7.4], the middle -8.0% [-11.1, -4.9]. In pulses per ring:
+2.75, -1.55, -0.47, net +0.71 of 38.7. By 100-unit bin the contrast is +1.3,
+5.5, +13.6, +23.3, +29.9, +33.8, +37.5, +40.0%, still rising at 800. For the
integral of the autocatalyst +23.6% [+19.3, +27.9]; for consumption +24.5%
[+20.1, +28.8]. In H1 histories, which lived under +1 from the start, +32.2%
[+27.9, +36.5].

**The registered reading.** The pre-registration took from I002's review the
rule that a second contrast excluding zero would mean that advance
information has value for persistence, on the ground that the two edges have
the same present statistics and differ only in the direction in time of the
relation. **The rule was unsound**, and the reading is withdrawn. A pulse
count in an interval can depend only on the feed up to that interval. The
region's next level has no path to it except through the neighbour's present
level. Under a rigid rotation "my neighbour holds my next level" at one
interval is the same fact as "my neighbour held my present level" at the
next. So the two edges can differ only through the neighbour's present level
and through the neighbour's past in relation to the region's own.

**It is wholly retrospective.** The evidence is the reviewer's *(S5,
`review/out/s5_edges.txt`)*, from the committed outputs, in the far arms,
where a neighbour's present level does not announce the region's next one.

- *A neighbour that now holds a high level does not pre-position pulses; it
  lowers the count at the facing edge.* Far arms, edge-zone count when the
  facing neighbour is now high minus when it is now low, within strata of
  the two regions' previous levels: -2.7% [-5.3, -0.2] of the mean edge
  count where the region is now low (H7; -3.7% [-6.5, -0.8] in H3), and
  -4.2% [-8.5, +0.1] where it is now high (-9.5% [-14.7, -4.2] in H3). At a
  boundary between a high and a low region the high side's edge holds 0.59
  pulses and the low side's 0.44.
- *The same asymmetry appears in far arms wherever a neighbour happened to
  run ahead.* Call the lead depth of an edge zone the number of consecutive
  past intervals over which its facing neighbour held the region's levels
  one interval ahead of it, and lag depth the same with the roles exchanged.
  Far-arm edge zones with lead depth at least D minus those with lag depth
  at least D, per cent of the mean edge count, beside the near arms' contrast
  in the D-th interval after the fork:

  | D | H7 far arms, lead minus lag | H7 near arms, D-th interval | H3 far arms | H3 near arms |
  | --- | --- | --- | --- | --- |
  | 1 | -0.5 [-1.9, +0.8] | +1.2 [-0.1, +2.5] | +1.7 [-0.5, +3.8] | +0.7 [-0.9, +2.3] |
  | 2 | +4.2 [+1.5, +6.9] | +5.5 [+2.8, +8.1] | +11.5 [+7.0, +15.9] | +7.7 [+4.7, +10.7] |
  | 3 | +9.9 [+3.5, +16.3] | +13.5 [+10.2, +16.9] | +15.1 [+7.1, +23.1] | +14.0 [+10.2, +17.8] |
  | 4 | +21.0 [+4.4, +37.7] | +23.3 [+17.8, +28.8] | +6.6 [-9.4, +22.7] (too few) | +23.2 [+18.9, +27.4] |

  In those far-arm edge zones the neighbour's present level agrees with the
  region's next level less often than chance (0.45 to 0.30). A far-arm table
  by lead depth, lag depth and present levels predicts for the near arms of
  H7 +21.7% [+19.6, +23.8] over the window, against +26.2% observed; the
  remainder, +4.5% [-1.3, +10.2], is what a cap at four intervals cannot
  follow.
- *The known zero is zero*: far arms, count when the neighbour's present
  level equals the region's next level minus when it does not, within
  strata: +0.9% [-2.4, +4.1] (H7), -3.0% [-7.8, +1.9] (H3).

**What contrast 2 measures.** Pulses are denser on the side of a region from
which its levels have been arriving, next to the neighbour that has been
running ahead of it. It is a spatial trace of the pattern's past motion. It
needs at least two intervals of coherent motion at a boundary; it is built
by the behind side losing more than the ahead side gains; and it does not
need, and is not helped by, a neighbour that announces. They followed what
was.

My own tables agree with this and did not establish it. The ahead-side edge
holds more pulses than the far arms' edges in every class of region (newly
high +0.045 pulses per region [+0.026, +0.065], staying high +0.097, newly
low +0.093, staying low +0.073) and at every present configuration of the
boundary it touches (+0.05 to +0.10), so it is not a response to the
neighbour's present level. (The table by region class was registered as
secondary; the table by boundary configuration was added after the
pre-registration and before production output was analysed, and the first
version of this report wrongly placed it under "registered as secondary".)
My comparison matched on the last two intervals found almost nothing
(expected +0.009 pulses per zone [-0.002, +0.020], observed +0.134 [+0.110,
+0.159]), because the asymmetry needs two and more intervals of coherent
motion.

Post hoc, mine (`posthoc.md`): in arm +1 of H7 the low-x edges exceed the
high-x edges by 6% in the first interval and 38% [29, 47] in the eighth, and
arm -1 reaches -37%; in H1 reversing the jump brings the asymmetry through
zero within 250 time units and to -56% [-74, -38] by 800. Arm -3 of H7
reaches -11% [-21, -2]; that is the separation-4 effect of the edge zero.

How pulses come to stand on that side (drift along a substrate gradient,
division across the boundary, or unequal death) is not established by
either of us. It needs pulse tracks, which were not stored.

### Contrast 3: first-stage data, and the reversal effect

Arm +1 minus arm -1 in the H1 histories, window (100, 800]: **-3.34%**
[-5.33, -1.35] (Bonferroni over three: [-5.89, -0.79]); by 100-unit bin
-7.3, -12.6, -7.5, -1.0, +0.8, 0.0, -0.6, -2.5%; lineage survival to 200 is
0.14 lower in the continuing arm [0.12, 0.16].

- It is the first stage's number. It stood in the first stage's "not read"
  table; its sign had been seen in one history and given by the reduced
  calculation before the addendum renamed it; and the second stage's
  calibrations, made on H7 histories, say nothing about arms from H1. The
  first version of this report listed it as a second-stage primary contrast.
  **That is withdrawn.** It is a description, read after the fact.
- It is the reversal effect and nothing else that can be seen: each
  region's own sequence of levels predicts -2.76% and the course bin by bin
  (table above); after that is subtracted, -0.58% [-2.92, +1.76] is left
  *(review, S4)*.
- **Acquired use: none detected** *(review, S7)*. The cleaner comparison in
  the same data avoids the reversed arm: in H1, continuing the announcement
  (arm +1) against breaking it without returning to earlier levels (arms +3
  and +5) gives +1.6% [+0.9, +2.4] in the first 100 time units and +2.0%
  [+1.1, +2.8] in the first 200. In H7, whose fields grew up without it, the
  near arms gain +1.2% and +1.1% over the same times. The difference is +0.5
  (standard error 0.4) and +0.8 (0.5): fields that grew up with the
  announcement do not detectably use it better.

### Detection limits achieved

Half-width of the interval, second stage (contrast 3: first stage):

| Quantity | 95% | Bonferroni | Expected in the prereg | I002 review's guess |
| --- | --- | --- | --- | --- |
| calibrations 1, 2, 3 | 1.0, 1.8, 4.1 | | 1.0 to 1.5 | |
| contrast 1 | 2.5% | 3.2% | 0.6 to 1.2% | 0.5% |
| contrast 2 | 4.7% | 6.0% | 2 to 4% | 1 to 2% |
| contrast 3 | 2.0% | 2.6% | 0.4 to 0.8% | |

The limits are two to five times worse than expected. Arms with different
jumps give each region a different sequence of levels, and the pulse count
depends on that sequence beyond the pair statistics that the pattern law
matches. The standard deviation between histories of the difference between
two arms, after averaging eight forks, is 6.3 to 6.7% for arms with
different jump sizes (+3 against +7 or +5), 2.5 to 2.9% for +3 against -3
and 1.6 to 2.4% for +1 against -1 (`posthoc.md`; the first version said "6
to 7% between two far arms", which holds only for the first kind). In the
first stage the difference between the jumps of 3 and 5 in how many of each
pattern's eight runs of three equal levels are high explains 0.32 of the
variance of calibration 3 (r = +0.57; `posthoc.md`, scripted after the
review). The reviewer's sequence table does better: correlations of +0.50
to +0.75 with calibration 3 and +0.68 with contrast 1.

### The displacement arms (secondary and separate)

From the H1 histories, at the same forks (switch instants), under the jump
rotation with s = +1 and not under the travelling drive: both fields rotated
by d and continued for 200 under the unchanged drive. Pulse count over
(0, 200], per cent of the untouched arm:

| Arm | d = 6 length units | d = 10 | d = 25 (one region) |
| --- | --- | --- | --- |
| leading, new(x) = old(x - d) | +3.8% [+3.1, +4.5], 12 of 12 | +5.9% [+5.1, +6.7], 12 of 12 | +11.0% [+10.1, +12.0], 12 of 12 |
| lagging, new(x) = old(x + d) | -0.3% [-0.9, +0.4] | -0.2% [-1.4, +1.1] | not run |
| leading minus lagging | +4.0% [+3.0, +5.1] | +6.1% [+4.6, +7.6] | |

**What this could and could not show.** The first version said that the
sign predicted by I006's lag account "is confirmed" and "holds". **That is
withdrawn**: it is true and it is not a test. Under the jump rotation at a
switch instant the pattern moves 25 length units towards high x. Moving the
fields d the same way moves them d/25 of the way to a perfect fit with the
levels about to come into force. That fields which fit their levels hold
more pulses is P26. No account could have predicted a loss for this arm. The
half of I006's prediction that could have failed, a loss for the lagging
arm, is absent by design under this drive, as the pre-registration said. So
the arms bear on I006 not at all, and its test under the travelling drive
remains to be run.

What they give is a scale: at production parameters, fields a whole region
ahead are worth 11% of the pulse count over 200 time units, and the first 6
and 10 length units are worth 0.34 and 0.54 of that, more than in
proportion. That is the ceiling for anything an anticipating population
could gain here.

### The prior prediction compared

The reduced calculation (`theory/I008-neighbour-supply-lag.md`; substrate
diffusion across a stationary boundary plus a local response of pulse
density that rises in 326 time units and falls in 46; nothing moves):

| Quantity | Predicted | Measured | |
| --- | --- | --- | --- |
| contrast 1 | +3.7% (+2.6 to +5.7) | +1.9% [-0.6, +4.4]; reviewer's adjusted +2.7% [+0.8, +4.5] | not decided by the registered test |
| contrast 2 | +0.3% | +26.2% [+21.5, +30.9] | wrong |
| ahead-side and behind-side edge against far arms | +4.3%, +4.0% | +16.8%, -9.5% | wrong: one gains, the other loses |
| calibration 2, first stage | -1.2% | -3.0% [-4.6, -1.4] | sign right, size low |
| arm +1 minus arm -1 in H1 | -1.35% | -3.3% [-5.3, -1.4] | sign right, size low |
| calibrations, second stage | +0.1, -0.3, -0.5% | +0.1, +0.3, +0.5% | within the intervals |

The calculation said in advance where it would break: it has nothing that
depends on where the pattern came from. That is where it broke. It got the
sign of the reversal effect and a third to a half of its size, because it
has one rise time of 326 where the count in fact goes on rising for more
than 500 time units.

I006's expectation for M01 as built was no effect of the relation between a
stretch and the place where its next level is found. For the number of
pulses, an interval of -1.3 to +5.1% against an expectation of zero and a
rival of 3.7% supports neither; the first version's "holds to the limit
stated" is withdrawn.

## Ablation

The far arms are the ablation: the relation between a region's next level
and its neighbour's present level is removed, with the spatial structure at
every instant, the levels on the ring and the temporal law at a point over
three switches after the fork kept. That removes most of the edge asymmetry
(what remains follows the pattern's pairs at separation 4) and does not
detectably change the ring's pulse count, at a resolution of 2.5%.

## Deviations

From `prereg.md` and from the design of I002's review, in order of weight:

1. **Calibration 2 of the registered design failed. Its contrasts are not
   read.** A second stage was run under `prereg_addendum.md`, committed
   (62496fd, 04:23:21) while the first campaign was running and before any
   calibration or contrast had been computed from production output; the
   second stage's model change, tests and configuration were committed
   (b2b7282) before its runs. It is a design chosen after the first was seen
   to be failing, registered before its own data existed, and it covers
   contrasts 1 and 2.
2. **Contrast 3 was presented in the first version as a second-stage primary
   contrast. It is first-stage data** (above).
3. **The law of the feed in time at a point is the same between arms only
   after the fork.** `prereg.md` and the first text of `SPEC.md` say the
   arms have the same law of the feed in time at every point over three
   switches. Across the fork the sequence at a point mixes the history's
   jump with the arm's, and on a ring of 32 regions that includes returns to
   levels held before. Interval after the fork in which each arm gives every
   region a level it held earlier, with the time since that holding ended
   (`posthoc.md`, by ring arithmetic; earlier holdings up to 12 intervals
   back):

   | Histories under | Arm +1 | Arm -1 | Arm +3 | Arm -3 | Arm +5 or +7 |
   | --- | --- | --- | --- | --- | --- |
   | +3 (H3) | 2nd: 1100; 5th: 1300; 8th: 1500 | 1st: 1100; **3rd: 300**; 4th: 1500; 6th: 700 | none | **every interval: 100, 300, 500, ...** | +5: 1st: 900; 4th: 700; 8th: 1500 |
   | +1 (H1) | none | **every interval: 100, 300, 500, ...** | 7th: 1700; 8th: 1500 | **1st: 300**; 2nd: 700; 3rd: 1100; 4th: 1500 | +5: 4th: 1500; 5th: 1100; 6th: 700 |
   | +7 (H7) | 1st: 900; 4th: 700; 8th: 1500 | 3rd: 700; 6th: 1500; 7th: 700 | 4th: 1500; 5th: 1100; 6th: 700 | **1st: 500**; 2nd: 1100; 7th: 900; 8th: 1500 | +7: none |

   The addendum's "no arm returns a region to a level it held within the
   700 time units before" is therefore false for arm -3 of H7 (500). A
   return after 300 time units costs about 3% in that interval; one after
   700 is not visible (+0.8% [-1.5, +3.0]) *(review)*.
4. What I had seen when the addendum was written: the mean pulse count of
   each arm for the first history of each condition, printed by a check of
   file structure (no script kept), and the reduced calculation's answer
   about reversed arms. The addendum says four histories had finished and
   the first version of this report said eight. **Nine** had: the ninth
   finished three seconds before the commit and is in it. None of the
   others had been opened, which cannot be verified from the record.
5. I read the first stage's contrast table while the second stage was
   running, after its design, rule and runs were fixed.
6. The pattern law (declared in the prereg): pair counts fixed at 16 and
   balanced over three switches, not only "equal at separations 1, 3 and 5".
   It leaves separation 4 unbalanced (about 19 unequal pairs of 32), and the
   edge zero and the far arms' edge counts follow it.
7. The model was changed between the stages (key `jump_set`). The default
   is bit-identical to the first version; tested, and first-stage histories
   were regenerated with the final binary and found identical.
8. `analysis/describe.py` gained two tables after the pre-registration and
   before any production output was analysed (edge zones by present
   boundary configuration; the comparison matched on two intervals). Both
   are post hoc. `analysis/posthoc.py` was written after the contrasts were
   read and extended after the review (returns, scatter between arms, runs
   of three). `theory/I008_lag_model.py designs` was added with the
   addendum.
9. The displacement arms were run under the jump rotation at switch
   instants and not under the travelling drive (declared in the prereg).
10. The widening foreseen for a failed third calibration was not needed by
    the rule. The third calibration passed in both stages with a half-width
    of 4%, which is not evidence that the far case is far.
11. The detection limits stated in the prereg were too optimistic by a
    factor of two to five.
12. The pilot's outputs were not kept, so the pilot numbers quoted in the
    pre-registration cannot be checked.
13. **Interruptions.** The server behind the session restarted twice, during
    and just after the second-stage campaign. Both campaigns ran detached
    and finished by themselves. Before analysis every one of the 36 output
    files was checked: the driver writes each file under a temporary name
    and renames it, no temporary file was left, every file loads with the
    expected arrays, and its identity checks are present and passed. No
    history was restarted or discarded. The reviewer confirmed this.
14. No web access was used by me. Novelty outside the repository rests on
    the reviewer's brief search.
15. After the review: the zone measure moved to `lib/zones.py` with tests;
    stored outputs unchanged (two histories regenerated and compared).

## Candidate principle

Two statements, each from one model at one parameter set, neither a
principle.

- **C1 (reworded after review).** Under a supply pattern that moves
  coherently, self-organised subsystems are denser on the side of each
  stretch from which its levels have been arriving. The asymmetry is
  produced by the past motion of the pattern and appears equally where
  nothing announces what comes next. A neighbour that already holds a high
  level, which is the only cue this medium offers, does not draw subsystems
  towards it before the level arrives. Whether the number that persist is
  higher when a stretch's next level is next to it is not decided here; the
  best estimate available is one to three per cent, arising after the
  switch.
- **C2 (restated after review).** The number of pulses a region carries
  depends on how long it has held its present level, over at least five
  switch intervals: 0.85, 1.49, 1.89, 2.27, 2.85, 3.25 pulses after 1 to 6
  or more intervals at the high level, and 1.39, 0.84, 0.75, 0.70, 0.64,
  0.54 at the low level *(review, S4)*. This is the slow rise and fast fall
  of pulse numbers that I002 measured (rise 326, fall 46) and that P26
  rests on, seen through a reversed sequence; what is added is the size of
  its consequence (a feed that retraces its past keeps 7 to 13% more pulses
  for 300 time units than one that goes on to new levels, from the same
  fields) and that the count is still rising after 500 time units, longer
  than the single rise time used so far. It is not the test of memory that
  P08 lacks: P08 concerns the record that consumption leaves in the
  substrate, and C2 concerns a region's pulse population and substrate
  together.

## Attempted derivation

`theory/I008-neighbour-supply-lag.md`, written before production. Summary:
substrate diffusing across a boundary mixes a neighbour's level into the
supply felt at the edge; under a jump of one region that makes the supply at
both edges smoother in time; with a slow rise and a fast fall of pulse
density a smoother supply holds more pulses (+3.7% on the ring, both edges
alike). Where it breaks: the measured effect is an asymmetry between the two
edges, which a local response to the present supply cannot give, because the
supply felt at the two edges is the same process read forwards and
backwards. What carries it is the pattern's past motion (the review's lead
and lag depths), through a mechanism not yet identified. For C2 the same
calculation gives the sign and a third to a half of the size.

## Relation to what was already known

- **I002 and P26.** I002 showed that pulse numbers hold valued information
  about the feed by persistence of the present level, and left advance
  information without an answer (X25). This iteration ran the design its
  reviewer specified. Two parts of that design were unsound: its mirror
  calibrations, for arms from a history with a direction, and its rule for
  the edge contrast.
- **I002 review, "What M01 lacks for anticipation"** (a cue that is not the
  supply; a response that can begin on a cue): consistent, and now with a
  number for the second: no pre-positioning at a low region's edge next to a
  high neighbour, to an upper limit of -0.2% of the edge count.
- **P26 and I002's rise and fall times**: C2 restates them and extends the
  time over which the count depends on the past.
- **P08**: not tested here (see C2).
- **I006 and P27.** Its expectation for M01 as built is neither supported
  nor contradicted for pulse number. Its displacement test was not tested by
  the arms run here. P27's condition is not tested.
- **X27** (the switch clock): the same in every arm.
- **K01, K02**: under the jump rotation a region's next level is unrelated
  to its present one, so a value of the neighbour relation would be
  information beyond the present level at the pulse.
- **D015**: persistence and consumption only. No statement about free
  energy is made.
- **P07**: the jump rotation is a designed instance of information about a
  location's future being present elsewhere. In M01 nothing was shown to
  act on it before it arrives.

## Novelty

- Against the repository *(review's judgement, which I share)*: the
  jump-rotation environment and its tests are new; the finding that mirror
  arms from a history with a direction are not mirror images is new and
  will recur in any forked design; in C2 the size and the length of the
  dependence are new and the rest is P26.
- Outside it I made no search. The reviewer made a brief one (two queries;
  one abstract and one first page through a summarising tool): populations
  that follow a favourable zone moving at constant speed, with asymmetric
  density profiles, are an established subject (Berestycki, Diekmann,
  Nagelkerke and Zegeling 2009), and so is the behaviour of pulses at a jump
  in a parameter (Yuan, Teramoto and Nishiura 2007). The edge asymmetry may
  be related to the first; the reviewer notes that the profile there is
  densest towards the leading border and here pulses collect on the side
  the levels come from. A literature request should read these before
  anything here is called new or called known.

## What it does not show

- **Not use of advance information, and not its absence in general.** In
  M01 the cue is the supply, so a value of the neighbour relation, however
  well measured, could not be assigned to information as against a
  favourable ordering of supply in space and time. What can be decided in
  M01 is whether anything responds before a change, and the answer is no, to
  the limit stated.
- **Not a value for persistence, and not its absence.** The whole-ring
  contrast is undecided between zero and a few per cent.
- The mechanism by which pulses collect on the ahead side is not
  established.
- The second stage exists because the first failed; its far-against-farther
  calibration resolves 4% and its edge zero has a non-zero expected value.
- One model, one dimension, one parameter set, twelve histories per
  condition, patterns from a constrained law, a threshold of 0.1 for a
  pulse, zones of 10 length units (the outputs store only that split).
  Dependence on any of these is unchecked.
- C2 does not separate pulse numbers from the substrate.
- I006's displacement prediction is untested.
- Nothing about free energy.

## Suggested next question

For the assessor; the reviewer's items 10 and 11 are adopted.

1. The whole-ring question is open at 1 to 3%. A confirmatory test should
   register the sequence-adjusted contrast, or use arms whose regions
   receive the same sequences of levels, with about 36 histories for a
   half-width of 1%; or register the first interval after the fork alone,
   which resolved 0.5% here. A positive answer would be the value of
   adjacency and not anticipation, so whether to run it is a question about
   M01's place in the programme.
2. Dead-end candidates: taking mirror arms from a history with a direction
   as mirror images; using an asymmetry between two sides, measured within
   an interval, as evidence about the direction in time of a relation.
3. How pulses come to stand on the ahead side needs pulse tracks kept from a
   regenerated campaign; no new design.
4. Anticipation in the programme's sense needs a cue that is not the supply,
   a subsystem able to change state on it, and arms whose sequences of
   levels at a point are the same across the fork as well as after it. The
   reviewer's conclusion that this closes M01 as built as a place to look
   for anticipation seems right to me.

## Response to review

All nine required changes are applied: edge names and the reading of
contrast 2 (1); contrast 3 moved out of the second stage (2); power, the
weight of one history, C1 reworded, the adjusted estimate cited as the
reviewer's (3); a dated note beneath the addendum, `SPEC.md` and the
deviations corrected, with the table of returns (4); what calibration 3 and
the edge zero could have missed, and the far arms' edge counts (5); the
displacement arms (6); C2 (7); the runs-of-three sentence scripted, the
scatter corrected, the boundary table marked (8); the zone measure in
`lib/` with tests (9). I verified the reviewer's count of nine histories
(the ninth file is in commit 62496fd) and the ring arithmetic of the
returns (`posthoc.md` reproduces the reviewer's list). The reviewer's other
numbers are cited as theirs and were not recomputed by me.

One point of fact, minor. Error 5 says that because the number of regions
with three equal consecutive levels is fixed at 8 by the pair counts, my
sentence about runs of three "can only concern sequences across the fork".
The total is fixed at 8, as the reviewer says, but its division between
runs of three high and runs of three low is not: under a jump of 3 the
twelve first-stage patterns have 3 to 5 high runs, under a jump of 5 also 3
to 5, and they differ between the two jumps in six patterns. The sentence
concerned that division within an arm, and the regression is now scripted
(`posthoc.md`: r = +0.57, 0.32 of the variance of first-stage calibration
3). The reviewer's sequence table is the better account and replaces it for
every purpose; this changes no verdict.
