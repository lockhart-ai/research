# I008 review: rules stated before the reviewer's own runs and sub-analyses

Written by the reviewer and committed before any of the runs or computations below were made.

What I had seen when this was written: the builder's report, pre-registration, addendum,
scripts and committed tables (including `analysis/out_stage2/posthoc.md`, which shows the
whole-ring count of every arm of the H1 and H7 histories by time bin, and `describe.md`);
the reproduction of four histories (R1, bit-identical); the builder's test suite (passes).
I had computed nothing of my own from the outputs. Everything below is therefore post hoc
with respect to the builder's tables, and is the reviewer's, not a pre-registered test.

Terms. Region j, interval k. `L_k(j)` is the feed level of region j in interval k. A history
runs under a base jump; an arm continues from a fork under another jump. "Edge zone" is the
10 length units at either end of a region. For an edge zone, the *facing neighbour* is the
region on the other side of that boundary.

## R4. Direct test of the builder's explanation of the failed calibration (new run)

Claim under test: arm -3 beat arm +3 in histories under +3 because arm -3 reverses the
history's own jump (it hands each region the levels it held before the fork in reverse
order), and not because of any difference between +3 and -3 as such.

Run: twelve fresh histories at the production parameters and pattern law (jump set 1,3,5),
base jump **-3** (condition Hm3), seeds 37001, 37011, ..., 37111, forks at 2000, 2400, ...,
4800, arms +3 and -3 only, continuation 800. Driver: the builder's `runs/run.py`, unmodified,
with a binary built by me from the committed source.

Measure and rule: the registered one (whole-ring pulse count over (100, 800], forks
averaged, per cent of the mean of the two arms, Student t over histories, 95%).

- Explanation confirmed if arm +3 minus arm -3 is positive with an interval excluding zero
  (the sign of calibration 2 flips with the history's direction).
- Explanation refuted if it is negative with an interval excluding zero (arms +3 and -3
  then differ for a reason unrelated to the history).
- Otherwise undecided; the half-width is given.

Also reported: "continuing minus reversing" pooled over H3 and Hm3 (24 histories), and its
time course by 100-unit bin.

## S4. The same explanation tested from the committed outputs (no new run)

A table gives the mean pulse count of a region in an interval as a function of the region's
own levels in that interval and the five before it (64 sequences), and nothing else. Levels
before the fork are rebuilt from the pattern and the base jump. The table is fitted on one
condition and applied to another, so no arm is predicted from itself: fitted on all arms of
H7 to predict H3 and H1; fitted on all arms of H3 to predict H7. Prediction for an arm: the
table applied to every region and interval of the window (100, 800], summed over the ring.

Read-outs, each as predicted against observed, per cent, per history, 95% t interval:
first-stage calibrations 1, 2, 3; contrast 3 (H1, arm +1 minus arm -1) and its time course;
second-stage calibrations 1, 2, 3 and contrast 1.

- If the predicted calibration 2 of the first stage and the predicted contrast 3 have the
  observed sign and at least half the observed size, the failure and contrast 3 are accounted
  for by each region's own sequence of levels (a reversed arm makes the sequence across the
  fork a palindrome), which is the builder's explanation in a testable form.
- "Does the same effect contaminate the second stage" is answered by the predicted values of
  the second-stage calibrations and of contrast 1: a predicted contrast 1 different from zero
  by more than 0.5% would be a bias of the second-stage design from sequences alone.
- Sensitivity: sequence length 4 and 8 instead of 6.

Separately, by arithmetic on the ring (no data): for each stage and arm, the first interval
after the fork in which a region is given a level it held before the fork, and how long
before, counting the wrap of the 32-region ring. The addendum says no second-stage arm does
this before its seventh interval; I will check that statement.

## S5. What the edge contrast measures (sub-analysis of the committed outputs)

Logical point, stated before the numbers: a pulse count in interval k can depend only on the
feed up to interval k. In arm +1 the low-x neighbour holds the region's next level
(`L_k(j-1) = L_{k+1}(j)`), which is the same relation as "the low-x neighbour held, one
interval ago, the level the region has now". So within an interval the "advance" edge is
distinguished from the other edge only by three things that are all past or present:
(a) the present level of the facing neighbour; (b) the past levels of the facing neighbour
in relation to the region's own; and nothing else. (c), the region's own next level, has no
causal path to a count in interval k except through (a). The sub-analysis measures (a) and
(b) where they are not tied to (c), which is in the far arms, and checks (c) as a known zero.

Data: far arms (jumps +3, -3 and the continuing far jump) of the H7 histories; the far arms
of H3 as a replication. Every edge zone in every interval, including the first after the fork.
Unit: history; 95% t intervals over the 12 histories.

- **(a)** Mean edge-zone pulse count when the facing neighbour is now high minus when it is
  now low, within strata of (region's previous level, region's present level, neighbour's
  previous level), strata equally weighted; given separately for regions now low and now high.
  "Substrate from a currently high neighbour pre-positions pulses" predicts a positive value
  for regions now low.
- **(b)** *Lead depth* D of an edge zone in interval k: the number of consecutive m = 1, 2, ...
  with `L_{k-m}(neighbour) = L_{k-m+1}(region)` (the neighbour has held the region's levels one
  interval ahead of it, for D intervals back). *Lag depth*: the same with the roles exchanged
  (`L_{k-m}(region) = L_{k-m+1}(neighbour)`). In a near arm, b intervals after a fork from a
  far history, every advance edge has lead depth at least b and every retrospective edge lag
  depth at least b. In far arms both occur by chance with frequency about 2^-D. Read-out: mean
  count of far-arm edge zones with lead depth >= D minus those with lag depth >= D, for D = 1
  to 5, as per cent of the far arms' mean edge count, beside the near arms' advance minus
  retrospective edge in the D-th interval after the fork.
  If the far-arm difference is positive and grows with D, the edge asymmetry is produced by a
  neighbour's past where no information about the region's next level is present.
- **(c)** In the same far-arm edge zones: count when the facing neighbour's present level
  equals the region's next level minus when it does not, within strata of the lead-depth and
  lag-depth class (0, 1, 2+). Must be zero (causality); a non-zero value would mean an error in
  my bookkeeping. Also reported: how often the two levels agree in the edges selected under
  (b), to show that (b) is measured where the neighbour does not announce.
- **Timing** (from the builder's stored bins): the near arms' edge contrast and whole-ring
  contrast in the first interval after the fork, when the announcement is fully present and
  the fields had no time to follow.

No new run is planned for this point unless the sub-analysis cannot give (a) and (b); the
reason will be stated in the review.

## S6. The whole-ring contrast: power, and an adjusted estimate

- Power: from the 12 per-history values of contrast 1, the standard deviation, the smallest
  effect detectable with 80% power at the 95% and Bonferroni levels, and the number of
  histories needed for a 95% half-width of 1% and for 80% power against 1%.
- Adjusted contrast 1 (exploratory): the S4 table fitted on H3 gives each H7 arm an expected
  count from its regions' own sequences. Adjusted contrast = (observed minus expected) of the
  near arms minus the same for the far arms, per cent of the far arms' observed mean. If the
  scatter of contrast 1 comes from the arms' different sequences, the adjusted interval is
  narrower. It is an estimate under a fitted model and will be labelled so.

## S7. Value of a kept announcement, where neither arm returns to remembered levels

From H1 histories (fields grown under +1): arm +1 (the announcement continues to hold) minus
the mean of arms +3 and +5 (it stops holding; neither arm hands a region a level it held
before, unlike arms -1 and -3), whole-ring pulse count, in (0, 100], (0, 200] and (100, 800],
per cent of the three arms' mean; with arm +3 minus arm +5 beside it as its zero; raw and
adjusted as in S6 (table fitted on H7). I had seen the builder's post hoc table of arm means
by bin for H1 before writing this, which suggests a positive value of about 2% in the first
400 time units; so this is a description with an interval and not a test.

## Statistics used throughout

Student t over histories as registered; beside it my own bootstrap over histories (100 000
resamples, percentile and bootstrap-t), a sign-flip test (all 4096 assignments), and the
ratio-of-means form of each percentage, for the headline calibrations and contrasts.

## Added during the review, each before its computation or run

**S8 (mirror test; added after S4 to S7 were computed).** Prompted by the far arms' edge counts in the builder's
results (15.97 pulses in the low-x edges against 16.85 in the high-x edges, second stage). Sub-analysis of the
committed outputs and of R4: the edge asymmetry of mirror-image protocols must sum to zero. Already computed when
this paragraph was written: sums of -15.0 (standard error 9.1) and -0.4 (7.0), and a negative mean asymmetry of
arms +s and -s in every condition (-1.3 to -5.7 per cent of the edge count, none excluding zero). That is
suggestive of a small left-right bias and decides nothing, so:

**R6 (new run, a case with a known answer for the zone measure; stated before it was run).** The zone measure
(`analysis/extract.py`) was written for I008 and has no test against a known answer. Under the unstructured
switching drive (drive 1 with p_stay = 0.5: every region redraws its level independently at every switch) nothing
in the model has a direction, so the low-x and high-x edge zones must hold the same number of pulses. Run: 16
histories at the production parameters, seeds 39001, 39011, ..., 39151, T = 4500, frames every 10 from t = 500,
measured with the builder's `extract.measures` unmodified. Read-out: (low-x edges minus high-x edges) as per cent
of the mean edge count, per history, 95% t interval over 16 histories.
- Interval includes zero: no bias detected, to the half-width stated.
- Interval excludes zero: the measure or the integrator has a left-right bias of that size. Contrast 2 is a
  difference between arms +1 and -1 of the same geometric quantity and would be unaffected in expectation; the
  zone zero likewise; the far arms' raw edge counts would not.
