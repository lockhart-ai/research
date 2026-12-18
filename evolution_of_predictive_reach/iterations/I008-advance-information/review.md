---
id: I008
date: 2026-12-18
status: reviewed
---

# Review: a clean test of advance information in M01

Written by a reviewer who did not build the work. Everything I ran is under
`review/`; rules for my own runs and sub-analyses were committed in
`review/prestated.md` before each was made (commits 1d15059 and 6d009f5).

Terms. A *jump* s is the number of regions by which the feed pattern is
rotated at every switch. A *history* is one run with its own pattern and
noise; a *fork* is a saved state of a history at a switch instant; an *arm*
is a continuation from a fork under some jump. H3, H1, H7 are the builder's
sets of twelve histories under jumps +3, +1, +7; Hm3 is my set under -3.
*Near arms* have jump +1 or -1, *far arms* +3 or -3. An *edge zone* is the 10
length units at either end of a region; its *facing neighbour* is the region
across that boundary. The builder's *advance edge* is the edge whose facing
neighbour now holds the region's next level; the *retrospective edge* is the
other one. Brackets are 95% Student-t intervals over histories unless marked.

## Recommendation

The work is honest, reproduces bit for bit, and reports its own failures.
Its numbers stand. Three of its readings need to change.

| Item | Verdict | In one sentence |
| --- | --- | --- |
| Model change (drive 3, key `jump_set`) | **Stands** | Existing drives and the first-stage path are byte-identical; the rotation, the pattern law and the feed's dependence on pattern, jump and step count are confirmed independently; nothing added reads the fields or the future. |
| First stage, calibration 2 failed (-2.99% [-4.58, -1.39]) | **Stands** | Reproduced; the builder's explanation is correct and now tested three ways. |
| First-stage contrasts not read | **Stands** | The registered rule was applied. |
| Legitimacy of the second stage | **Stands narrowed** | A pre-registered test on fresh data for contrasts 1 and 2, of a design chosen after part of the first stage had been seen; contrast 3 is not second-stage data and is not confirmatory. |
| Second stage, calibrations 1 and 2 | **Stand** | +0.06% [-0.97, +1.08] and +0.29% [-1.55, +2.14]. |
| Second stage, calibration 3 (far against farther) | **Stands narrowed** | Passes, and resolves only 4%; it cannot show that 75 length units is far. |
| Second stage, zone zero | **Stands narrowed** | Passes by the rule, but its expected value is not zero: it follows the pattern's unbalanced pairs at separation 4 (r = +0.77 in both stages). |
| Contrast 1, whole ring (+1.87% [-0.63, +4.38]) | **Stands narrowed** | "Not detected, up to 5% not excluded" is right and is a statement of low power (13% against a true 1%); "position and not number" (C1) does not follow; adjusted for the arms' sequences the estimate is +2.7% [+0.8, +4.5] (mine, exploratory). |
| Contrast 2, edges (+26.2% [+21.5, +30.9]) | **Number stands; the registered reading does not stand** | It is a trace of the pattern's past motion, reproduced in far arms where no neighbour announces anything; a currently high neighbour lowers the count at the facing edge. |
| Contrast 3 (-3.34% [-5.33, -1.35]) | **Number stands; not a second-stage contrast** | Same data and same number as the first stage; the builder's reading (return to earlier levels) is right, and each region's own sequence of levels predicts it (-2.8%, and bin by bin). |
| Candidate C2 (memory with value) | **Stands narrowed** | It is the slow rise of pulse numbers seen through a reversed sequence; largely P26 and I002's rise and fall times restated. |
| Displacement test | **Numbers stand; "I006's sign holds" is not earned** | Under this drive the leading arm's gain follows from P26 alone; the half of I006's prediction that could have failed was not testable. |

Bearing on the root question, in brief (more below): M01 as built shows no
response that begins before a change, to a stated limit, and the edge
asymmetry is retrospective in full. Whether the relation between a region's
next level and its neighbour's present level has value for persistence is
not decided by the registered test and is probably positive at about 1 to 3
per cent; if so it accrues after the switch, by spread from the neighbour.

## Reproduction

**Histories.** Four histories of my choice, regenerated with a binary I built
from the committed source and the builder's driver: H3 h7 and H1 h4 (first
stage), H7 h5 and H7 h10 (second stage). Every array of every file is
identical to the committed one (19, 28, 19, 19 arrays), identity checks 6 of
6 each (`review/out/r1_reproduce.txt`). The builder's test suites pass
(`out/tests_model.txt`, `out/tests_lib.txt`).

**Completeness** (`r3_complete.py`). All 36 committed output files load, have
the arrays and shapes the configuration implies, finite values, the right
seeds, 6 of 6 identity checks (216 of 216), zone counts that sum to the ring
count in every bin, patterns that satisfy their law, and logged levels that
are the specified rotation of the levels before the fork in every arm and
interval. No temporary file is left. No two histories share a pattern up to
rotation, reflection or exchange of levels. The two restarts left nothing
partial.

**Analysis.** `analyse.py`, `describe.py` and `posthoc.py` rerun on the
committed outputs give `results.json`, `tables.md`, `describe.*` and
`posthoc.md` byte-identical to the committed ones for both stages; the
reduced calculation's two outputs likewise. I recomputed the calibrations,
the primary contrasts, their parts, the time courses and the displacement
table with code of my own (`r3_recompute.py`): every number agrees with the
report's tables to the digits given, with the exceptions listed under
"Errors". `analyse.py` and `extract.py` have not changed since the commit
that holds the pre-registration.

**Headline intervals with my own statistics** (100 000 bootstrap resamples
over histories; exact sign-flip test; per cent of the reference):

| Quantity | t, 95% | Percentile bootstrap | Bootstrap-t | Sign-flip p | Bonferroni t |
| --- | --- | --- | --- | --- | --- |
| Stage 1, calibration 2 | -2.99 [-4.58, -1.39] | [-4.31, -1.60] | [-4.46, -1.28] | 0.002 | |
| Stage 2, calibration 1 | +0.06 [-0.97, +1.08] | [-0.85, +0.89] | [-1.25, +0.96] | 0.90 | |
| Stage 2, calibration 2 | +0.29 [-1.55, +2.14] | [-1.28, +1.84] | [-1.55, +2.16] | 0.73 | |
| Stage 2, calibration 3 | +0.50 [-3.55, +4.55] | [-3.03, +3.83] | [-4.25, +4.21] | 0.78 | |
| Stage 2, zone zero | +3.50 [-0.60, +7.59] | [-0.11, +6.87] | [-1.66, +7.15] | 0.09 | |
| Contrast 1 | +1.87 [-0.63, +4.38] | [-0.13, +4.14] | [-0.22, +4.75] | 0.12 | [-1.33, +5.08] |
| Contrast 2 | +26.22 [+21.51, +30.93] | [+22.30, +30.28] | [+21.74, +31.43] | 0.0005 | [+20.18, +32.25] |
| Contrast 3 | -3.34 [-5.33, -1.35] | [-4.97, -1.59] | [-5.10, -0.91] | 0.006 | [-5.89, -0.79] |
| Displacement, leading, d = 6 | +3.79 [+3.05, +4.52] | [+3.15, +4.40] | [+3.00, +4.49] | 0.0005 | |
| Displacement, leading, d = 10 | +5.92 [+5.11, +6.74] | [+5.23, +6.63] | [+5.11, +6.78] | 0.0005 | |

For the quantities in this table the ratio-of-means form of the percentage
differs from the per-history form by at most 0.1. No conclusion depends on the choice of interval.
Contrast 1 depends on one history: h5 gives +11.4%; without it the estimate
is +1.0% [-0.8, +2.8]; the median is +1.5%.

### Order and integrity

From commit times, file times and the run logs (both agree to the second):

| Time | Event | Evidence |
| --- | --- | --- |
| 03:50:49 | Drive 3 and its tests committed | 837c654 |
| 04:03:15 | `prereg.md`, production configuration, driver, `analyse.py`, `extract.py` committed | 9e69aa1 |
| about 04:03:24 | First campaign starts | H3 h0 written 04:07:57 after running 273 s |
| 04:07:57, 04:08:54 | First history of each condition finished; the builder looked at their arm means | his statement; no script |
| 04:23:18 | Ninth history finished (H3 h4) | file time, log |
| 04:23:21 | Addendum committed, with that ninth file in the same commit | 62496fd |
| 04:33:03 | First campaign ends (24 histories) | log; outputs committed 04:33:35 |
| 04:33 to 04:36 | First-stage calibrations computed; calibration 2 fails | message of b2b7282 |
| 04:34:32, 04:34:51 | Source changed (`jump_set`); binary rebuilt, after the first campaign had ended | file times |
| 04:36:30 | Second stage's model change, tests and configuration committed | b2b7282 |
| about 04:36:36 | Second campaign starts | H7 h0 written 04:39:46 after 190 s |
| 04:49:51 | First-stage analysis outputs committed, second campaign running | 80f073e |
| 04:51:33, 04:51:48 | Second campaign ends; outputs committed before analysis | d711d5d |
| 04:56:42 | Second-stage analysis and report committed | efdacb8 |

- `prereg.md` was committed before any production run, by nine seconds.
  Rule 1 is met. The pilot's outputs are not committed, so the pilot numbers
  quoted in the pre-registration cannot be checked.
- The addendum was committed before any second-stage run (13 minutes
  before) and its rules were fixed before any second-stage outcome existed.
  The second stage's configuration was committed six seconds before its
  campaign started.
- **Nine** histories had finished when the addendum was committed, not four
  (addendum) and not eight (report): the ninth finished three seconds before
  the commit and is in it. This changes nothing of substance.
- **What had been seen before the second stage's rules were fixed**: the
  pilot at other parameters (all contrasts); and, by the builder's
  statement, the mean pulse count of each of the five arms for one H3
  history and one H1 history. Those ten numbers contain one history's worth
  of calibrations 1 to 3 and of contrasts 1 and 3. They do not contain the
  edge contrast. I cannot verify that nothing else was opened; there is no
  script for that check. The addendum's design choices that were made with
  this knowledge: a base jump of +7, the far arms kept at +3 and -3, and the
  renaming of contrast 3.
- The first-stage contrast table was read while the second stage ran, after
  its design, configuration and analysis script were fixed. Nothing could
  depend on it.

**Judgement.** For contrasts 1 and 2 the second stage is a legitimate
pre-registered test: fresh histories, rules and analysis code fixed before
its data existed, outputs committed before analysis. It is a test of an
amended design, and the amendment was prompted by data, which the builder
says. Its contrasts 1 and 2 can bear the weight of a registered test, within
the limits of its third calibration and its zone zero. **Contrast 3 cannot.**
It is computed from the first stage's H1 histories; it is the same number
(-3.34%) that stands in the first stage's "not read" table; its sign had
been seen in one history and predicted by the reduced calculation before the
addendum renamed it; and the calibrations that are said to license it were
made on H7 histories, which say nothing about arms from H1. It is a
description, and a good one.

## Built-in answers

`r2_model.py`, with binaries built from three commits (before the option,
first stage, second stage):

1. Drives 0, 1 and 2 at parameters and seeds of my choice, with a restart
   under a new noise stream and a substituted field: every output file is
   byte-identical between the source before the change and the present one.
2. Drive 3 with the default jump set, base run and arms restarted under
   +1, -1, +3, -3, +5: byte-identical between the first-stage source, the
   present source, and the present source with `jump_set=1,3,5`.
3. The logged level of region j in interval k equals g[(j - s k) mod 32] in
   my own implementation for s from -7 to 7 over 70 switches. For s = +1 the
   next level of region j is the present level of region j - 1. On restart
   with another jump the levels in force are kept and rotated by the new
   jump.
4. Forty patterns for each of the jump sets 1,3,5 and 1,3,7: 16 high
   regions and exactly 16 unequal cyclic pairs at separations 1, 2, 3, 5, 6,
   9, 10, 15 and at 1, 2, 3, 6, 7, 9, 11, 14. The unconstrained separations
   are not balanced: 19.1 and 18.9 unequal pairs at separation 4, 19.8 and
   19.4 at separation 12, 14.5 and 15.2 at separation 8.
5. On passive medium without diffusion the feed that acts, read back cell
   by cell and step by step, equals the level rebuilt from the pattern, the
   jump and floor(step / switch steps) (largest deviation 1.3e-5, the
   precision of the stored frames). The drive log is byte-identical when
   autocatalyst, noise, noise seed, reaction and diffusion constants, feed
   levels, output cadence and state saving change.
6. I read the diff line by line. The only statement that changes levels
   during a run is the rotation. No added line reads u or v. Nothing refers
   to a level that is not yet in force. Rule 7 is met.

One thing in the design, not in the code, is not as stated. The
pre-registration says every arm has "the same law of the feed in time at
every point" up to three switches. That holds within an arm. It does not
hold across the fork: there the sequence of levels at a point mixes the
history's jump with the arm's, and on a ring of 32 regions this includes
wrap-around coincidences. This is what broke the first stage and it is not
absent from the second (see "The failed calibration").

## Tuning

Set by hand and not varied by anyone: the edge zone of 10 length units, the
threshold 0.1, the window (100, 800], the jumps, the number of regions, the
feed levels, the switch interval. The outputs store zones only at the one
split, so I could not vary it. What I varied: the window (time courses
below); the length of the sequence in my tables (4, 6, 8 intervals; 4 is too
short and says so, 6 and 8 agree); the condition on which each table is
fitted (seven fits, all within 0.6 percentage points). The pattern law is a
tuning choice with consequences: balancing separations 1 to 3 switches
leaves separation 4 unbalanced by about three pairs of 32, and both the zone
zero and the far arms' edge counts follow it (below).

## Measurement

- **The zone measure had no test against a known answer** (rule 3); it lives
  in `analysis/extract.py`, not in `lib/`. I supplied one (R6, rule stated
  first): 16 histories under the unstructured switching drive, where nothing
  has a direction. Low-x minus high-x edge count: -1.0% [-7.6, +5.7] of the
  edge count. No bias detected, to 6.7%. The scatter between histories is
  large (standard deviation 12.5% over 4000 time units): pulse arrangements
  keep a left-right imbalance for a long time, which is why every
  edge-asymmetry interval in this iteration is wide.
- **Mirror test** (S8). For mirror-image protocols the edge asymmetry must
  change sign. H3 against Hm3: sums of -15.0 (standard error 9.1) for the
  continuing arms and -0.4 (7.0) for the reversing arms; nothing detected.
  The far arms' raw edge counts in the second stage are 15.97 (low-x) and
  16.85 (high-x), not "16.4 and 16.4" as the report says; the difference is
  within this scatter.
- Contrast 2 is the difference between arms +1 and -1 of one geometric
  quantity, so a left-right bias would cancel in it. It is safe on this
  count.
- The estimator of the primary contrasts is a mean over 12 independent
  histories; t, two bootstraps and a sign-flip test agree. Histories are
  independent (separate seeds, distinct patterns). H1 is used three times:
  contrast 3, the displacement test and its reference.

## The failed calibration and what it says about the second stage

**The builder's explanation is correct.** Three tests.

1. *Timing* (`r3_recompute.py`). Calibration 2 of the first stage by
   100-unit bin: -6.4, -12.0, -7.9, -1.0, +1.2, +0.7, -0.4, -1.6%. It is the
   same course as contrast 3 (-7.3, -12.6, -7.5, -1.0, ...), where the
   reversed arm is -1. The first stage's calibration 1 is off zero exactly
   where the ring arithmetic puts arm -1's first return to an earlier level:
   -3.7% [-5.4, -2.1] and -3.1% [-4.7, -1.6] in the third and fourth
   intervals, and nowhere else.
2. *Each region's own sequence of levels predicts it* (S4,
   `s4_sequences.py`). A table of the mean pulse count of a region by its
   levels in the present and the five preceding intervals, fitted on the H7
   histories only and applied to H3 and H1, gives:

   | Quantity | Observed | Predicted from own sequences |
   | --- | --- | --- |
   | Stage 1, calibration 2 | -2.99% [-4.58, -1.39] | -3.08% [-3.60, -2.56] |
   | its first four bins | -6.4, -12.0, -7.9, -1.0 | -7.0, -11.8, -7.4, -1.5 |
   | Stage 1, calibration 1 | -0.92% [-2.44, +0.59] | -0.57% [-1.12, -0.03] |
   | Contrast 3 (H1) | -3.34% [-5.33, -1.35] | -2.76% [-3.53, -1.98] |
   | its first four bins | -7.3, -12.6, -7.5, -1.0 | -7.4, -11.6, -7.2, -1.1 |

   The table itself shows the memory: a region that has been high for 1, 2,
   3, 4, 5, 6 or more intervals holds 0.85, 1.49, 1.89, 2.27, 2.85, 3.25
   pulses; one that has been low holds 1.39, 0.84, 0.75, 0.70, 0.64, 0.54.
   The count is still rising after 500 time units. A reversed arm makes the
   sequence at every point a palindrome about the fork, which lengthens runs
   of equal levels. That is all "return to remembered levels" needs to mean.
   A table of four intervals is too short and predicts only -0.8%.
3. *The mirror experiment* (R4, new run; `review/out/Hm3_h*.npz`). Twelve
   fresh histories under a jump of **-3**, arms +3 and -3. If the cause is
   the reversal, the favoured arm is now +3. Arm +3 minus arm -3 over the
   registered window: +1.66% [-1.59, +4.92] (8 of 12 positive). By the rule I
   stated in advance this is undecided on the window: the sign has turned
   but the interval includes zero. The difference from the first stage's
   value is +4.65 (standard error 1.65), so a difference between +3 and -3
   as such is rejected as the cause, at 2.8 standard errors. In the first three intervals, where
   the effect lives, continuing minus reversing is -6.6% [-7.5, -5.8],
   -9.6% [-11.1, -8.2] and -5.4% [-7.7, -3.1], against -6.4, -12.0 and -7.9
   in H3. The sequence table predicts +2.0% for this run. Pooled over both
   directions (24 histories), continuing minus reversing is
   -2.33% [-4.02, -0.64].

**Does it contaminate the second stage?**

- *Contrast 3: yes, entirely.* It is the reversal effect. After the
  sequence table is subtracted, -0.58% [-2.92, +1.76] is left: no acquired
  use is detected, to 2.3%. A comparison that avoids the reversed arm
  exists in the same data and is given under S7 below.
- *Calibrations and contrast 1: not detectably.* The addendum's statement
  that under +7 "no arm returns a region to a level it held within the 700
  time units before" is wrong: it ignores the wrap of the ring. Arm -3
  hands every region, in its first interval, the level it held 500 to 600
  time units before the fork (3 = 7 x 5 mod 32); arms -1, +1 and +3 do so
  after 700 time units in their third and seventh, fourth, and sixth
  intervals (full list in `out/s4_sequences.txt`). The size of such returns
  can be read from the first stage: a return after 300 time units costs
  about 3% in that interval; one after 700 time units is not visible
  (+0.8% [-1.5, +3.0]). The second stage's calibrations by bin show
  nothing, and the sequence table (fitted on H3) predicts +0.15%, -0.27%
  and -0.61% for its three calibrations. So +7 is far enough in time at the
  resolution available, which is about 1%.
- *What +7 changes besides.* The pattern law (another set of balanced
  separations), and therefore which sequences occur across the fork. The
  sequence table predicts for contrast 1 a value of -0.8% [-2.2, +0.6] from
  the arms' own sequences alone, with a scatter between histories of 2.2%.
  The builder's reduced calculation gives -0.4% for the same thing. So the
  registered contrast 1 carries a small bias against the near arms and most
  of its scatter from this source. That is not a flaw of +7 in particular;
  the first stage has it too (-0.45%).

## The edge contrast

**What each edge faces.** Write L_k(j) for the level of region j in interval
k. In arm +1, L_{k+1}(j) = L_k(j - 1).

| In arm +1 | Low-x edge of region j (the "advance edge") | High-x edge (the "retrospective edge") |
| --- | --- | --- |
| Facing neighbour | j - 1 | j + 1 |
| Neighbour's present level | the region's **next** level | the region's **previous** level |
| Neighbour's previous level | the region's **present** level | the region's level two intervals ago |
| Neighbour's next level | unrelated to the region's present, previous and next | the region's **present** level |
| In words | the neighbour runs one interval **ahead** of the region | the neighbour runs one interval **behind** |

Arm -1 is the mirror image. Two things follow before any number.

First, a pulse count in interval k can depend only on the feed up to
interval k. The region's next level has no path to it except through the
neighbour's present level. So within an interval the two edges can differ
only through (a) the present level of the facing neighbour and (b) the
neighbour's past in relation to the region's own. "(c), information about
the region's own next level" is not a third cause; it is (a) under another
name, and it has a consequence of its own only after the switch.

Second, under a rigid rotation "my neighbour holds my next level" at k is
the same fact as "my neighbour held my present level" at k + 1. No rotation
can separate them. What can be separated is whether anything happens at the
edge *before* the level arrives, and whether an asymmetry needs an
announcement at all. Both can be done from the committed outputs, in the far
arms, where a neighbour's present level does not announce the region's next
one. No new run was needed. (`s5_edges.py`, rules stated first; H7 far arms
+3, -3, +7; H3 far arms as replication.)

**(a) A currently high neighbour does not pre-position pulses; the facing
edge holds fewer.** Far arms, edge-zone count when the facing neighbour is now high
minus when it is now low, within strata of the region's and the neighbour's
previous level:

| | H7 | H3 |
| --- | --- | --- |
| Region now low | -2.7% [-5.3, -0.2] of the mean edge count | -3.7% [-6.5, -0.8] |
| Region now high | -4.2% [-8.5, +0.1] | -9.5% [-14.7, -4.2] |
| Region low for two intervals, neighbour low before and newly high | -5.2% [-9.1, -1.4] | -3.8% [-8.1, +0.6] |

The raw means say the same: at a boundary between a high and a low region,
the high side's edge holds 0.59 pulses and the low side's 0.44. Pulses stand
on the high side. In the near arms the advance edge's excess over the far
arms is the same whatever the neighbour's present level (+0.05 to +0.10
pulses in all four configurations, the builder's table), so it is not a
response to the cue. And a neighbour that *was* high one interval ago is
worth nothing to the facing edge of a region that has just turned high:
-1.7% [-5.1, +1.8].

**(b) The neighbour's past produces the asymmetry, without any
announcement.** Call the *lead depth* of an edge zone the number of
consecutive past intervals over which its facing neighbour held the
region's levels one interval ahead of it, and *lag depth* the same with the
roles exchanged. In a near arm, D intervals after a fork, every advance edge
has lead depth at least D and every retrospective edge lag depth at least D.
In far arms both happen by chance. Far-arm edge zones with lead depth at
least D minus those with lag depth at least D, per cent of the mean edge
count:

| D | H7 far arms: lead minus lag | How often the neighbour's present level equals the region's next, in those | H7 near arms, D-th interval: advance minus retrospective | H3 far arms | H3 near arms |
| --- | --- | --- | --- | --- | --- |
| 1 | -0.5 [-1.9, +0.8] | 0.45 | +1.2 [-0.1, +2.5] | +1.7 [-0.5, +3.8] | +0.7 [-0.9, +2.3] |
| 2 | +4.2 [+1.5, +6.9] | 0.41 | +5.5 [+2.8, +8.1] | +11.5 [+7.0, +15.9] | +7.7 [+4.7, +10.7] |
| 3 | +9.9 [+3.5, +16.3] | 0.32 | +13.5 [+10.2, +16.9] | +15.1 [+7.1, +23.1] | +14.0 [+10.2, +17.8] |
| 4 | +21.0 [+4.4, +37.7] | 0.30 | +23.3 [+17.8, +28.8] | +6.6 [-9.4, +22.7] (9 histories; too few such edge zones) | +23.2 [+18.9, +27.4] |

The far arms show the near arms' asymmetry, with the same growth in depth,
in edge zones where the neighbour's present level agrees with the region's
next level *less* often than chance. A far-arm table of edge counts by lead
depth, lag depth (each capped at four) and the two present levels, built
from the other eleven histories, predicts for the near arms of H7 an
asymmetry of +2.1, +7.6, +16.1, +25.6% in the first four intervals
(observed +1.2, +5.5, +13.5, +23.3) and +21.7% [+19.6, +23.8] over the
registered window (observed +26.2%); the remainder, +4.5% [-1.3, +10.2], is
what a cap at four intervals cannot follow. In H3 the same holds to depth
three.

**(c) The known zero is zero.** Far arms, count when the neighbour's
present level equals the region's next level minus when it does not, within
strata of depth class and present levels: +0.9% [-2.4, +4.1] (H7),
-3.0% [-7.8, +1.9] (H3).

**So what contrast 2 measures.** Pulses are denser on the side of a region
from which its levels have been arriving, that is, next to the neighbour
that has been running ahead of it. It is a spatial trace of the pattern's
past motion and is retrospective in full. It needs at least two intervals of
coherent motion at a boundary (the builder's two-interval matching could
therefore not find it, which is his "+0.009 expected"), it is built by the
edge on the lagging side losing more than the other gains (far arms, depth
two and more: -9% to -17% against +2% to +7%), and it does not need, and is
not helped by, a neighbour that announces. The rule taken from I002's
review, that a contrast 2 excluding zero would mean "advance information has
value for persistence", was wrong as a rule: both zones do have the same
present statistics, but a count cannot differ between them by "the direction
in time of the relation" except through the past. That error is the earlier
reviewer's, and the builder did not follow it; his caveat (b) should be
strengthened from "cannot say whether" to "followed what was".

**The far arms are not neutral for this measure.** The zone zero of each
history follows the number of unequal pairs of its pattern at separation 4:
slope +1.7% per pair (standard error 0.5), r = +0.77, in H7, and +1.3 (0.3),
r = +0.77, in H3. Under a jump of 3, separation 4 ties a region's level to
its neighbour's one interval earlier or later, weakly and with the sign of a
reversed near arm. With 18.9 unequal pairs on average the zone zero's
expected value is a few per cent above zero, which is what was found (+3.5%).
It passed because it resolves 4%. Contrast 2 is a difference within the
near arms and is untouched, and so are its two parts against the far arms,
which average arms +3 and -3; the zone zero is the one quantity that does
not average them.

## The whole-ring contrast

- **Is the statement right?** Yes: +1.87% [-0.63, +4.38], Bonferroni
  [-1.33, +5.08]; no effect detected; up to 5% not excluded. It must be read
  with its power.
- **Power** (`r3_recompute.py`). The standard deviation between histories
  is 3.94%. At the 95% level the test had 13% power against a true effect of
  1%, 36% against 2%, 84% against the reduced calculation's 3.7%; at the
  Bonferroni level 5%, 20% and 67%. The effect it would detect four times in
  five is 3.5% (4.3% Bonferroni). So the result does not separate zero from
  the prediction it was meant to test.
- **What 1% would need.** In the same design, 62 histories for a 95%
  half-width of 1% and 124 for 80% power against a true 1%. The scatter is
  not noise of the dynamics. It is the arms' different sequences of levels:
  the sequence table predicts each history's contrast with a correlation of
  +0.68 to +0.71.
- **Adjusted estimate (mine, exploratory; rule stated first, then seven
  variants as a check)** (`s6_adjusted.py`). Subtracting what the table
  predicts from each arm's own sequences:

  | | Contrast 1, window (100, 800] |
  | --- | --- |
  | As registered | +1.87% [-0.63, +4.38] |
  | Adjusted, table from H3, six intervals (the stated rule) | **+2.67% [+0.81, +4.54]**; Bonferroni [+0.29, +5.06]; sign-flip p = 0.004 |
  | Other tables (eight intervals; from H1; from H3 and H1; from the other eleven H7 histories; from H3's far arms only) | +2.60 to +2.86, all intervals above zero |
  | Table of four intervals | +2.30% [-0.18, +4.78] |
  | Adjusted, without history h5 | +2.03% [+0.70, +3.35] |
  | Stage 2 calibrations adjusted the same way | -0.09% [-0.84, +0.66]; +0.56% [-1.10, +2.22]; +1.13% [-1.63, +3.89] |
  | First stage, adjusted (its reversed far arm is removed by the table) | +4.09% [+1.93, +6.26] |

  By window, adjusted: +1.17% [+0.63, +1.71] in the first 100 time units,
  +1.13% [+0.34, +1.92] in the first 200, +1.48% [+0.13, +2.83] in
  (200, 400], +3.75% [+0.68, +6.82] in (400, 800]. With the adjustment, 36
  histories would give a half-width of 1%.
- **Reading.** This is a post hoc estimate under a fitted model, made by a
  reviewer who had seen the builder's tables. It is not a registered result
  and it needs a registered confirmation. But it is consistent across fits,
  its zeros stay at zero, the four secondary measures the builder reports
  lean the same way, and the first stage agrees. The fair statement of the
  iteration is: *the number of pulses probably is higher in the near arms,
  by about 1 to 3 per cent; the registered test could not show it.* The
  report's sentence "what it was shown to matter for is their position ...
  their number was not shown to depend on it" is true; candidate C1, which
  turns it into "shows in where the subsystems stand and not, to a few per
  cent, in how many persist", should not stand as worded.

**Where such a gain would come from** (S7, `s7_acquired.py`). At a fork of an
H7 history the fields are the same in every arm and carry no coherent past.
In the near arms each region then receives the level its neighbour just
held; in the far arms an unrelated one. The near arms are ahead already in
the first 100 time units (+1.2% [+0.6, +1.7], adjusted). Nothing in those
fields was prepared for the arm that followed, so this gain arises after the
switch: a region whose new level its neighbour has just held is next to
fields that fit that level. In H1, where fields grew up under the
announcement, continuing it (arm +1) against breaking it without returning
to earlier levels (arms +3 and +5) gives +1.6% [+0.9, +2.4] in the first 100
time units and +2.0% [+1.1, +2.8] in the first 200 (its zero, arm +3 minus
arm +5, in the first 200: 0.0% [-1.4, +1.5]). The difference between coherent and
non-coherent fields is +0.5 (standard error 0.4) and +0.8 (0.5): fields that
grew up with the announcement do not detectably use it better. For scale,
fields moved a whole region forward, so that they fit the coming levels
exactly, gain 11.0% over the same 200 time units.

## The displacement test

The numbers reproduce: +3.8%, +5.9%, +11.0% for the leading arm at 6, 10 and
25 length units; -0.3% and -0.2% for the lagging arm.

"The sign predicted by I006's lag account for the leading arm is confirmed"
is true and is not a test. Under the jump rotation at a switch instant the
pattern moves 25 length units towards high x. Moving the fields d towards
high x moves them d/25 of the way to a perfect fit with the levels about to
come into force (at d = 25 the fit is exact). That fields which fit their
levels hold more pulses is P26. No account of anything could have predicted
a loss for this arm. The half of I006's prediction that could fail, a loss
for the lagging arm, is absent by design under this drive, as the
pre-registration said. So the test bears on I006 not at all, and the
travelling-feed version remains to be run.

What it does show is a scale: at production parameters, being a whole region
ahead is worth 11% of the pulse count over 200 time units, and the first 6
and 10 length units are worth 0.34 and 0.54 of that, more than in
proportion. That is the ceiling for anything an anticipating population
could gain here; the near arms realise about a tenth to a fifth of it.

## Statistics

- Histories are independent; the unit is right; forks are averaged first.
- Multiplicity: Bonferroni over three contrasts within a stage is as
  registered. The second stage's family in fact holds two fresh contrasts,
  since the third is the first stage's. The calibrations are uncorrected,
  which is conservative for passing four of them.
- The "four secondary measures that lean positive" (integral of v,
  consumption, survival to 200 and 400) are computed from the same runs as
  the count and move with it. They are one piece of evidence.
- Post hoc material is kept apart and labelled, with one slip: the table of
  edge zones by present boundary configuration was added after the
  pre-registration and is cited under "registered as secondary".

## Errors

1. Addendum: "no arm returns a region to a level it held within the 700
   time units before". False with the ring's wrap (arm -3: 500 time units,
   first interval). Consequence not detectable.
2. Addendum and report: four, then eight, histories finished at the
   addendum's commit. Nine.
3. Report, "Result": the far arms' edge zones hold 16.0 (low-x) and 16.9
   (high-x) pulses, not 16.4 and 16.4.
4. Report, "Detection limits": "the scatter between two far arms of one
   history is 6 to 7%" holds for +3 against +7 or +5; for +3 against -3 it
   is 2.9%, and for +1 against -1 1.6%. Mirror arms share their sequence
   statistics, which is why calibration 3 is the weak one.
5. Report, same paragraph: "the counts of runs of three equal levels
   explain about a third of it (post hoc)". No committed script produces
   this (rule 2). Within an arm the number of regions with three equal
   consecutive levels is fixed at 8 by the pair counts, for every jump in
   the set (checked on 80 patterns), so the statement can only concern
   sequences across the fork. Remove it or script it; `s4_sequences.py`
   gives the correlations that replace it (+0.50 to +0.75 for calibration
   3, +0.68 for contrast 1).
6. Report, second-stage table: contrast 3 is listed as a second-stage
   primary contrast with a Bonferroni interval. It is first-stage data.
7. `prereg.md` and `SPEC.md`: "the same law of the feed in time at every
   point" is true within an arm and false across a fork.

None of these changes a number in a table.

## Alternative explanations

Dealt with above: the edge contrast as a trace of the past (established);
the null of contrast 1 as low power with a small bias against the near arms
(established) and a real effect of 1 to 3% (exploratory); the reversal
effect as each region's own sequence (established); the displacement gain as
P26. One I could not settle: *how* pulses come to stand on the lagging side
(drift up a substrate gradient across the boundary, division across it, or
unequal death). The far-arm numbers say only that the lagging side loses
more than the leading side gains. This needs pulse tracks, which were not
stored.

## Novelty

- Against the repository: the jump-rotation environment and its tests are
  new. The finding that mirror arms from a chiral history are not mirror
  images is new and useful (it will recur in any forked design). C2 is the
  slow rise and fast fall of pulse numbers (I002; P26) seen through a
  reversed sequence; what is new in it is the size and that the count is
  still rising after five intervals at one level, which is longer than the
  single rise time of 326 used so far. P08's "no test of the record as
  memory" is not what C2 tests: C2 concerns each region's pulse population
  and substrate together, not the record left by consumption.
- Outside it, from a brief search only (two queries; one abstract and one
  first page read through a summarising tool, no full text): populations
  that follow a favourable zone moving at constant speed, and the asymmetric
  density profiles they take, are an established subject (Berestycki,
  Diekmann, Nagelkerke and Zegeling 2009, "Can a species keep pace with a
  shifting climate?", https://link.springer.com/doi/10.1007/s11538-008-9367-5),
  and so is the behaviour of pulses at a jump in a parameter, at least in a
  three-component system (Yuan, Teramoto and Nishiura 2007, Physical Review
  E 75, 036220,
  https://eprints.lib.hokudai.ac.jp/repo/huscap/all/22083/PRE75-3.pdf). The
  edge asymmetry may be related to the first. I would not assume it: as
  summarised to me, the density there is highest towards the leading border
  with a long tail behind, and here pulses collect on the side the levels
  come from. I found nothing on a pattern that rotates in jumps. A
  literature request should read these before anything here is called new
  or called known.

## Does the claim match the evidence

Standard claimed: existence, physics alone. The headlines are careful and
mostly weaker than the evidence would allow; the builder declined the
reading his own registered rule offered him. Where wording is still stronger
than the evidence, or weaker than it now is:

- Short answer 2 and the header of the second-stage table present three
  second-stage contrasts. Two.
- Short answer 4 and "What it does not show", (b): "it cannot say whether
  they respond to what is coming or have followed what was". It can now:
  they followed.
- C1, second half, as above.
- C2: "holds information about supply levels that ended up to several
  hundred time units ago, beyond what the present level carries, and this
  has value" is right; "the first positive test of memory in M01" should
  say what is remembered (how long a region has held its level) and that it
  follows from known rise and fall times.
- "I006's expectation ... holds for the number of pulses to the limit
  stated (3.2%)": a limit of 3.2% against an expectation of zero and a
  rival of 3.7% is not support for either.
- The displacement sentence, as above.

### Bearing on the root

Does M01 as built show anticipation, its absence to a stated limit, or
neither? It depends on which of two things is meant, and the iteration, with
this review's sub-analyses, answers one of them.

*A response that begins before the change.* Absent, to a limit. A neighbour
that now holds a high level, which is the only form a cue can take in M01,
does not raise the pulse count at the facing edge of a low region; it lowers
it by 2.7% of the edge count, and the upper end of the interval is -0.2%
(H7; -0.8% in H3). Nothing is pre-positioned. The large edge asymmetry is
produced by the past and appears equally where nothing is announced.

*Value of the relation between a region's next level and its neighbour's
present one* (the Kolchinsky-Wolpert sense the design was built for).
Neither shown nor excluded by the registered test (-1.3 to +5.1%). My
exploratory estimates put it at about +1 to +3% of the pulse count, against
a ceiling of 11% for fields that fit the coming levels. If a registered test
confirms it, the mechanism is already visible: the gain appears after the
switch, in fields that had no chance to prepare, because the level's new
place is next to its old one. That is following over a short distance. It is
information about the future only in the sense that where a supply is now
tells where it will be next; no subsystem acquires or carries it.

Is I002's reviewer right that this cannot be decided where the cue is the
supply? Half right, and for a further reason than the one given. Right: a
value of the neighbour relation, however well measured, cannot be assigned
to "use of advance information" as against "a favourable ordering of supply
in space and time", because in M01 they are one thing. Wrong: the same
review held that the edge contrast could decide it ("only the direction in
time of the relation differs"); it cannot, in M01 or in any model, because a
count is a function of the past, and under a rigid rotation the advance
relation at one interval is the retrospective relation at the next. And too
pessimistic on one point: whether anything responds *before* a change is
decidable in M01, and the answer is no. For the programme this closes M01 as
a place to look for anticipation. A test needs a cue that is not the supply,
a subsystem able to change state on it, and, this iteration adds, arms whose
sequences of levels at a point are the same across the fork as well as
after it.

## Objections and resolution

| Objection | Severity | Resolution |
| --- | --- | --- |
| The second stage was designed after first-stage data were seen | Moderate | Declared by the builder. Rules, code and configuration were fixed before its data. Accept as a registered test of an amended design for contrasts 1 and 2 |
| Contrast 3 is first-stage data presented as a second-stage primary contrast | Major for that contrast | Move it out of the primary table; report as description. The builder's reading of it is confirmed by S4 and R4 |
| The registered reading of contrast 2 (advance information has value) | Was major | The builder did not adopt it. S5 shows the contrast is retrospective in full. Rename the edges; strengthen caveat (b) |
| Contrast 1 is a null of low power, carried in part by one history, with a design bias against the near arms; C1 words it as an absence | Major for C1 | Reword C1; state power; add the adjusted estimate as exploratory; a registered confirmation is needed |
| The addendum's claim that +7 removes returns to earlier levels ignores the ring's wrap | Minor | Correct it. Consequence below 1% by three checks |
| Calibration 3 resolves 4%; the zone zero has a non-zero expected value | Moderate | State both. Contrast 2 unaffected; its parts against the far arms shift by about two points |
| "I006's sign holds for the leading arm" | Moderate (wording) | Not a test under this drive. Report the gains as a scale |
| The zone measure had no known-answer test and is not in `lib/` | Minor | R6 gives one (no bias, to 6.7%). Move the measure to `lib/` with that test |
| An unscripted number in the report | Minor | Remove or script |
| Novelty outside the repository unchecked by the builder | Minor | Brief search here; literature request |

## Required changes

1. **Contrast 2.** Withdraw the terms "advance edge" and "retrospective
   edge" in favour of names that say what the edges are (for instance: the
   edge towards the neighbour that runs ahead, and the edge towards the one
   that runs behind). State what it measures as under "So what contrast 2
   measures". Replace caveat (b)'s "cannot say whether" by the result of S5.
   Record that the rule taken from I002's review was unsound.
2. **Contrast 3.** Take it out of the second stage's primary table. Report
   it as first-stage data read after the fact, with the sequence prediction
   and R4 beside it, and with the cleaner comparison of S7 for "acquired
   use" (none detected: +0.5 to +0.8, standard errors 0.4 to 0.5).
3. **Contrast 1 and C1.** Give the power. Say that one history carries half
   the estimate. Reword C1 so that it does not assert an absence. Cite the
   adjusted estimate as the reviewer's and exploratory. Drop "I006's
   expectation holds for the number".
4. **Addendum and deviations.** Correct the statement about 700 time units
   and the number of histories finished (nine). Add to `SPEC.md` and to the
   deviations that the law of the feed at a point is the same between arms
   only after the fork, with the list of returns for each arm.
5. **Calibration 3 and the zone zero.** State what each could have missed,
   and that the zone zero follows the pattern's pairs at separation 4.
   Correct the far arms' edge counts (16.0 and 16.9).
6. **Displacement.** Replace "confirmed" by a statement of what the test
   could and could not show under this drive. Keep the numbers as a scale.
7. **C2.** State it as the dependence of a region's pulse count on how long
   it has held its level, give the table, and relate it to I002's rise and
   fall times and to P26. Remove the reference to P08 or say how it differs.
8. Remove or script the sentence on runs of three; correct "6 to 7%
   between two far arms"; mark the boundary-configuration table as added
   after the pre-registration.
9. Move the zone measure to `lib/` with a known-zero test.

For the assessor, not the builder:

10. The whole-ring question is open at the level of 1 to 3%. A confirmatory
    test should register the sequence-adjusted contrast, or better use arms
    whose regions receive the same sequences (the builder's next question
    2), with about 36 histories for a half-width of 1%; or register the
    first interval after the fork alone, which resolved 0.5% here. Whether
    it is worth running is a question about M01's place in the programme:
    a positive answer would be the value of adjacency, not anticipation.
11. Dead-end candidates: taking mirror arms from a history with a direction
    as mirror images; using an asymmetry between two sides, measured within
    an interval, as evidence about the direction in time of a relation.

## Not checked

The 32 production histories I did not regenerate. Any dependence on edge
width, threshold, feed levels, noise, region length or switch interval. The
pilot (its outputs are not committed). What the builder looked at before
the addendum, beyond his statement. The mechanism by which pulses collect on
the lagging side. The internals of the reduced calculation (I checked only
that its outputs regenerate). The full texts of the two works named under
Novelty. I006's review was read from `main`, since it is not in this
worktree.

## Reviewer's files

All under `review/`. Runs used a binary built from the committed `rd1d.c`
with `gcc -O3 -march=native`; scratch was under `/tmp`; each output file was
written under a temporary name and renamed. The two new runs (R4, R6) took
about 13 minutes on two processes.

| File | What it does | Output under `review/out/` |
| --- | --- | --- |
| `prestated.md` | Rules R4, S4 to S7, then S8 and R6, each committed before its run or computation | |
| `r1_reproduce.py` | Regenerates four histories and compares every array | `r1_reproduce.txt` |
| `r2_model.py` | Independent checks of the model change | `r2_model.txt`; builder's suites in `tests_model.txt`, `tests_lib.txt` |
| `r3_complete.py`, `r3_recompute.py` | Completeness of the 36 files; tables, intervals and power recomputed | `r3_complete.txt`, `r3_recompute.txt` |
| `configs_r4.json`, `r4_run.py`, `r4_analyse.py` | R4: twelve histories under -3 | `Hm3_h*.npz`, `r4_run.log`, `r4_analyse.txt` |
| `s4_sequences.py` | S4: returns on the ring; own-sequence table; predictions for both stages | `s4_sequences.txt` |
| `s5_edges.py` | S5: the edge contrast taken apart; zone zero against separation 4 | `s5_edges.txt` |
| `s6_adjusted.py`, `s7_acquired.py` | S6, S7: adjusted whole-ring contrast; kept against broken announcement | `s6_adjusted.txt`, `s7_acquired.txt` |
| `s8_chirality.py`, `r6_zone_null.py`, `r6_analyse.py` | S8, R6: mirror test; known zero for the zone measure | `s8_chirality.txt`, `R6_h*.npz`, `r6_analyse.txt` |
| `rv.py` | Shared helpers | |
