---
id: I002
date: 2026-12-18
question: Q2.2 (with Q3.2 item 2)
scope: physics-alone
standard: existence
models: [M01@d834644]
seeds: [D0: 20001-20053, D1: 21001-21113, D3: 23001-23113, D2: 22001-22113, D0x (post hoc): 24001-24233]
status: run
verdict: pending
---

# Report: function in M01

Every number comes from `analysis/out/summary.md` (tables T1 to T4, written
by `analysis/summarise.py`), `analysis/out/fit.md` (post hoc description) or
`analysis/out/results.json`. `run_all.sh` regenerates all of it from
`runs/configs.json` and `runs/configs_d0x.json`. Brackets are 95% intervals
over independent histories (Student t; 12 histories, 6 for D0, 24 for the
extension). "B" is the half-width of the Bonferroni interval for the eight
primary contrasts. Percentages are of the comparison arm's pulse count in the
same time window. "Measured" and "interpretation" are kept apart.

Words used below. A *fork* is a saved state of a run. Every *arm* is a
continuation of the same run A from a fork, with the same drive and noise
from then on, and with fields substituted at the fork. The *twin* is a
separate run under the same drive realisation with other noise; fields taken
from it are the sham. The *independent* run is under another realisation of
the same drive law. The effect of interest is always independent minus twin.
*Lineage survival* to H is the share of the pulses present at the fork that
still have a descendant H time units later.

## Short answer to the brief

1. Measured. Under the Markov drive D1, pulses persist less well when the
   fields are continued under a drive realisation that did not shape them:
   20% fewer pulses over the first 200 time units ([-26, -14], B 9.4), and
   lineage survival to 200 of 0.65 against 0.88. Persistence in M01 does
   depend on the relationship between the fields and the drive.
2. Measured, and exact in principle. All of that effect is tracking of the
   present feed level. Fields from the independent history, rearranged so
   that each region's fields come from a region at the same present level,
   do as well as the twin (+1.5% [-4, +7]); the share of the deficit this
   explains is 1.08 [0.85, 1.45]. It is not prediction, and under D1 and D3
   nothing else is possible (K01, K02).
3. Measured. The substrate record matters a little. Replacing the substrate
   away from live pulses with that of an independent history, against the
   twin's, changes the pulse count by -1.0% to -1.5% under D1 when at most 2
   length units around each pulse are kept, by -0.4% at 4 and -0.2% at 8.
   Under the unstructured drive D3 the sign is the other way (+1.2% to +2.0%
   at 1 or less, nothing from 4 on). The part of the record that is specific
   to a run's own pulses has no detectable value under D1 (twin minus
   untouched within 0.2%).
4. Measured. Under the travelling drive D2, removing the relation by which a
   stretch's future feed is present upstream did not lower persistence
   (+1.1% [+0.4, +1.9] over 400 time units; +0.2% [-0.1, +0.5] in the first
   100). The pre-registered contrast, upstream-scrambled minus
   downstream-scrambled, is -2.3% [-3.1, -1.5] (B 1.2) and so differs from
   zero, against the prediction. It differs because scrambling the
   downstream neighbour raises the count more (+3.4%) than scrambling the
   upstream one, and both effects grow for as long as they were followed.
   This does not show that advance information has value. See the caution
   below.

Interpretation. Function in M01, in the reading D015 allows, exists only as
tracking of the present supply. A later iteration on self-reinforcement has a
record effect of one to two percent, of either sign, reaching two to four
length units, to work with, and no measured value of advance information.

## How each known entry constrained the design

- **D015, KL01, KL07, C8.** Only persistence and substrate consumption are
  reported. Nothing here is a statement about free energy, work or gain.
- **K12, K16.** The template (remove the informational content, hold the rest
  fixed) became: same drive and noise after the fork, fields substituted,
  twin as sham. For the travelling drive the matched pair is the two mirror
  roles of the comb.
- **Kolchinsky and Wolpert 2018.** The effect of interest is their value of
  information: viability with the relationship intact (twin) minus viability
  with each side keeping its own statistics (independent).
- **I001, X08, X09, C25.** No mutual information is estimated. The pilot ran
  at other parameters; no production-parameter run preceded the
  pre-registration.
- **K01, K02.** A fresh drive stream with the present state kept was not run,
  because its effect is exactly zero; the drive effect is labelled tracking
  in advance; the level-matched arm measures how coarse the tracking is; D3
  at a switch instant is used as a zero with realistic scatter.
- **P08.** The record arms test whether the substrate away from pulses is
  used. Twin minus untouched is reported for the part of the record specific
  to a run's own pulses.
- **P09.** Pre-registered expectation: no arm better than untouched. See
  result 7.
- **Rule 7.** The restart facility changes no equation; masks are computed by
  the observer before a continuation starts.

## Result

### Calibration (T1)

| Case | Independent minus twin, pulse count (0, 200] | Verdict |
| --- | --- | --- |
| D0, pre-registered, 6 histories | +1.41% [+0.24, +2.59] | fails the rule as written |
| D0, post hoc extension, 24 new histories | +0.59% [-0.81, +1.99] | passes |
| D0, all 30 histories pooled | +0.75% [-0.38, +1.87] (+0.53 pulses [-0.27, +1.32] of 70) | |
| D3 at a switch instant, 12 histories x 4 forks | +0.41% [-4.28, +5.10]; lineage survival to 200: 0.787 against 0.803, -0.016 [-0.043, +0.010] | passes |
| D0 record, all radii | between -0.00% and +0.01%, intervals within 0.02% | passes |

The pre-registered rule said the method fails if the interval excludes zero
and the estimate exceeds 1%, and that nothing else is reported as a finding
until the cause is found. The D0 drive contrast met both conditions. Under D0
the twin and the independent run are exchangeable (they differ only in their
noise seed), so the expected difference is exactly zero and the candidate
cause was chance. Twenty-four further histories with new seeds, drive arms
only, give an interval that includes zero, and show per-history differences
from -5.6 to +4.3 pulses, where the first six happened to lie between +0.4
and +2.2. I conclude the first result was a chance exclusion. Two cautions:
20 of the 30 differences are positive, and the D0 lattice is still filling
at the fork times (67 to 74 pulses, counts drifting upward), so D0 is a weak
calibration with frozen, run-specific counts. The calibration that carries
weight is D3 at a switch instant, which has turnover and resolves 4.7%.

### 1. Relationship to the drive (T1, T1b, T1c)

| Drive, fork | Twin count | Pulse count (0, 200] | Autocatalyst | Consumption | Lineage survival to 200 |
| --- | --- | --- | --- | --- | --- |
| D1, inside an interval | 57.8 | -20.1% [-26.2, -14.0] (B 9.4) | -19.4% [-24.1, -14.7] | -20.0% [-24.4, -15.6] | 0.649 against 0.880: -0.230 [-0.286, -0.175] |
| D3, inside an interval | 40.0 | -5.3% [-9.1, -1.5] (B 5.9) | -5.1% [-8.1, -2.1] | -4.9% [-7.8, -2.0] | 0.785 against 0.779: +0.006 [-0.021, +0.033] |
| D3, switch instant | 39.5 | +0.4% [-4.3, +5.1] | -0.6% [-4.5, +3.4] | -0.9% [-4.8, +3.0] | -0.016 [-0.043, +0.010] |
| D2, whole pattern | 32.2 | -0.4% [-15.3, +14.5] | -1.8% [-19.3, +15.8] | -1.9% [-19.8, +16.0] | 0.734 against 0.781: -0.047 [-0.128, +0.034] |

Time course under D1, pulse count: -4% [-15, +6] in (0, 50], -27% [-33, -21]
in (50, 100], -24% [-29, -20] in (100, 200], -17% [-22, -13] in (200, 400],
-8% [-12, -3] in (400, 600]. Frame by frame the deficit is largest at
t = 100 (16.0 +- 3.0 pulses of 57) and is 3.3 +- 2.5 at t = 600: it has not
fully closed at the end of the continuation.

Under D3 inside an interval the deficit is -9.3% [-14.1, -4.5] in (50, 100]
and is not distinguishable from zero after 200. Its 95% interval excludes
zero and its Bonferroni interval does not; it was not a primary contrast.
Under D2 the design resolves only 15%, because pulse numbers under the
travelling drive differ widely between histories; this is a null with a poor
detection limit and says little.

Twin minus untouched under D1 is +0.8% [-0.6, +2.3]: replacing the fields by
the twin's costs nothing detectable.

### 2. How much is tracking of the present (T2, fit.md)

Exact part. Under D1 and D3 the continuation depends on the past of the drive
only through its present state, so every drive effect is carried by the
relation between the fields and that present state (theory note, section 1).

Measured part, D1:

- Share of fork-time pulses that sit in regions whose feed is high just after
  the fork: twin 0.835 [0.804, 0.865]; independent 0.525 [0.474, 0.577];
  level-matched 0.781 [0.758, 0.804].
- At the fork the independent arm has 18.1 pulses too few in currently-high
  regions and 19.0 too many in currently-low ones, of 57.8. The excess in low
  regions is unchanged for 30 time units, then collapses: half gone by t = 46,
  +1.1 left at t = 100. The deficit in high regions does not start to close
  until about t = 100 and is half closed at t = 326.
- Lineage survival to 200 of pulses in currently-low regions: 0.407 in the
  independent arm against 0.885 in the twin (-0.478 [-0.528, -0.428]). In
  currently-high regions: 0.886 against 0.880. A pulse in a low region
  survives as well as any other if the density around it was set by that low
  feed; it dies if the density was set by a high feed.
- Level-matched minus twin: +1.5% [-4.1, +7.1] in pulse count, +1.3% in
  autocatalyst, +1.2% in consumption. Shuffled minus twin: -19.2%
  [-26.5, -11.8]. Independent minus shuffled: -0.9% [-3.3, +1.5], so seams
  alone do nothing to the count. Share of the deficit explained by matching
  the present level of each region: 1.08 [0.85, 1.45] for the count, 1.07
  [0.90, 1.34] for the autocatalyst, 1.06 [0.90, 1.33] for consumption.
- One measure is not fully restored: lineage survival to 200 is 0.796 in the
  level-matched arm against 0.880 in the twin (-0.084 [-0.104, -0.064]).
  Interpretation: pulses cut or crowded at region seams are replaced by
  divisions, so the count recovers while some fork-time lineages end. The
  shuffled arm shows the same extra loss against the independent arm
  (0.589 against 0.649).

So under D1 the whole effect on pulse number, autocatalyst and consumption,
within an uncertainty of about a seventh, is that pulse density matches the
present feed level region by region. Under D3 the same decomposition is
undetermined (share 0.84 with an interval from -4.5 to +7.0), because the
effect itself is small.

### 3. Record substitution (T3, fit.md)

D1, 12 histories x 4 forks, untouched count 57.4. Substrate replaced on
cells farther than r from every live pulse; the pulses are the same in both
arms.

| r kept | Cells replaced | Independent minus twin, pulse count (0, 200] | Consumption | Lineage survival to 200 | Twin minus untouched, pulse count |
| --- | --- | --- | --- | --- | --- |
| none (whole ring) | 100% | -1.47% [-2.27, -0.67] (B 1.23) | -1.53% [-2.18, -0.88] | -0.025 [-0.037, -0.014] | -0.09% [-0.30, +0.12] |
| 0 | 74% | -1.47% [-2.16, -0.78] (B 1.06) | -1.58% [-2.14, -1.01] | -0.023 [-0.033, -0.013] | -0.05% [-0.21, +0.12] |
| 1 | 60% | -1.36% [-1.91, -0.81] (B 0.85) | -1.51% [-1.98, -1.03] | -0.020 [-0.030, -0.010] | -0.06% [-0.15, +0.04] |
| 2 | 51% | -1.00% [-1.32, -0.68] (B 0.49) | -1.24% [-1.55, -0.93] | -0.013 [-0.018, -0.008] | -0.03% [-0.09, +0.03] |
| 4 | 43% | -0.41% [-0.65, -0.18] (B 0.36) | -0.88% [-1.13, -0.62] | -0.004 [-0.008, -0.000] | -0.03% [-0.09, +0.02] |
| 8 | 27% | -0.16% [-0.31, -0.01] (B 0.23) | -0.46% [-0.62, -0.30] | -0.001 [-0.005, +0.002] | -0.03% [-0.06, +0.01] |

By the pre-registered rule the effect is present at every radius up to 4 and
suggestive at 8. It is small: about 0.8 pulses of 57. It does not fade within
600 time units (at r = 0: -2.1% in (100, 200], -1.8% [-2.7, -1.0] in
(400, 600]). The count effect falls with r roughly as exp(-r/3.8) (post hoc
fit); the consumption effect falls more slowly.

D3, 12 histories x 4 forks, untouched count 39.5 (secondary, not among the
primary contrasts): independent minus twin is +2.03% [+1.42, +2.64] for the
whole ring, +1.89% [+1.21, +2.56] at r = 0, +1.16% [+0.40, +1.92] at r = 1,
+0.66% [-0.15, +1.47] at r = 2, +0.08% and -0.12% at r = 4 and 8. It fades:
+0.4% [-0.4, +1.1] in (400, 600] at r = 0. Twin minus untouched under D3 is
within 0.25% for r up to 2 and is -0.35% [-0.59, -0.11] at r = 4 and -0.28%
[-0.48, -0.09] at r = 8 (unadjusted intervals, twelve such comparisons).

Interpretation, not tested further. The substrate that matters is within two
to four length units of a pulse, which is less than the substrate transport
length (4.5 to 10). An unrelated history's substrate is on average richer
close to this run's pulses, because this run's pulses, and its twin's, sit
where depletion is. Under D3, where regions are not full, that is a windfall
and yields extra pulses for a few hundred time units. Under D1, where high
regions are full, autocatalyst rises at first (+5.7% in (0, 50] for the
whole ring) and pulse number then falls and stays lower. Farther out the
independent substrate is poorer and consumption drops at once (-1.8% in
(0, 50] at r = 4). Either way the effect belongs to the part of the record
shared with the twin, that is, the part tied to the drive's history. By the
exact statement of section 1 it is again a relation to the drive's present
state, held in the substrate.

The record of a run's own predecessors (P08), in so far as the twin's record
differs from it, has no detectable value under D1: detection limit 0.04% to
0.21% of the pulse count depending on r. Under D3 there is a suggestive cost
of about 0.3% at r of 4 and more.

### 4. Advance information under the travelling drive (T4)

12 histories x 8 forks, 30 windows of 25 length units per fork, each window
observed in every role with its own feed identical. S (a window two away is
scrambled) is indistinguishable from the untouched run (+0.01%
[-0.01, +0.03]).

| Contrast, pulse count | (0, 400] | (0, 100] | (100, 200] | (300, 400] |
| --- | --- | --- | --- | --- |
| U minus D (primary) | -2.30% [-3.08, -1.51] (B 1.21) | -0.36% [-0.77, +0.05] | -1.32% [-2.20, -0.45] | -4.20% [-5.95, -2.45] |
| U minus S: upstream neighbour scrambled | +1.12% [+0.36, +1.87] | +0.21% [-0.12, +0.54] | +1.08% [+0.05, +2.10] | +1.92% [+0.61, +3.22] |
| D minus S: downstream neighbour scrambled | +3.41% [+2.89, +3.94] | +0.57% [+0.35, +0.80] | +2.40% [+1.78, +3.01] | +6.12% [+4.79, +7.45] |
| X minus S: the window itself scrambled | +5.15% [+1.58, +8.73] | -0.23% [-1.72, +1.26] | +3.52% [-0.54, +7.57] | +10.58% [+5.30, +15.87] |

Autocatalyst and consumption follow the count for D minus S (+2.9%, +3.0%)
and for U minus D (-2.5%, -2.7%), and are not distinguishable from zero for
U minus S (+0.35% [-0.23, +0.92], +0.36%). In the 10 length units next to
the scrambled neighbour the count effect is +2.4% [+0.5, +4.2] for U and
+9.1% [+7.7, +10.5] for D.

What this shows and does not show.

- Removing the relation that makes a stretch's future present upstream did
  not lower any viability measure, at any time. In the first 100 time units,
  in which the first unannounced arrivals reach every point of a window, U
  minus S is +0.21% [-0.12, +0.54] for the whole window and +0.54%
  [-0.22, +1.29] for its upstream 10 length units. The detection limit there
  (half-width) is 0.33% of the count for the whole window, and the interval
  excludes a loss larger than 0.12%.
- The pre-registered contrast U minus D is not zero. The prediction was
  wrong. The pre-registration said a non-zero U minus D would mean advance
  information matters beyond the mirror-image relation. I do not draw that
  conclusion, for three measured reasons: both seams raise the count instead
  of lowering it; the effects are near zero at first and grow steadily over
  400 time units, which is the signature of a population adjusting to a
  changed environment, not of responses that are late by a lead of 20 to 40
  time units; and a window scrambled itself, with a seam on each side, gains
  about the sum of the two (+5.2% against +1.1% + 3.4%).
- Interpretation, not tested. A seam is a place where the feed on the two
  sides is independent at all times, so a boundary between high and low feed
  sits still there for up to 100 time units instead of sweeping past at 0.25.
  Pulses next to a stationary boundary do better than pulses next to a moving
  one, more so when the moving pattern runs towards the seam than away from
  it. Why the two sides differ by a factor of three I have not explained.
- The comb therefore changes more than the pre-registration listed under
  "not equal". It keeps each neighbour's own law but not the joint spatial
  statistics of the feed across the seam. The limit stated in advance (the
  precursor and the lateral supply are one quantity) turned out to bite: the
  test cannot separate advance information from the present spatial
  structure of the supply. As a test of prediction it is inconclusive in its
  pre-registered form, and negative in the narrower sense of the first point.

### 5. Viability measures against each other

Pulse count, total autocatalyst and consumption agree in sign and nearly in
size in every contrast except the first 50 time units of the whole-ring
record substitution. Lineage survival is the more sensitive measure where
individuals are lost and replaced (level-matched arm) and the less sensitive
where the population shrinks slowly.

### 6. Pre-registered predictions against outcomes

| Prediction | Outcome |
| --- | --- |
| D0 zero | Failed the rule as written with 6 histories; zero with 24 more (see Calibration) |
| D3 at a switch instant zero | Met: +0.4% [-4.3, +5.1] |
| D1 drive, count (0, 200]: -13% (-8 to -18) | Not met in size: -20.1% [-26.2, -14.0]. Sign met. The interval overlaps the range |
| Largest deficit -16% (-10 to -22) near t = 90 (60 to 150) | Time met (t = 100). Size not met: -28% |
| Count (400, 600]: -3% (-1 to -6) | Not met: -7.8% [-12.5, -3.2] |
| Consumption (0, 200]: -8% (-4 to -13) | Not met: -20.0% [-24.4, -15.6]. Consumption fell as much as the count |
| Lineage survival to 200: -0.25 (-0.15 to -0.35) | Met: -0.230 [-0.286, -0.175] |
| Level-matched within 3% of twin | Met for the count (+1.5%), with an interval of +-5.6% that is wider than the tolerance |
| Shuffled equals independent within 3% | Met: -0.9% [-3.3, +1.5] |
| D3 inside an interval: -6% (-3 to -10) | Met: -5.3% [-9.1, -1.5] |
| D2 whole pattern: -3% to -10% | Not testable: resolution 15% |
| D1 record at r up to 2: -1% to -5%; timescale estimate -5% | In the range, at its low end: -1.0% to -1.5%. The timescale estimate is three to five times too large |
| Record effect falls with a length scale of 5 to 10 | Not met: about 4 for the count |
| Twin minus untouched within 1% | Met: within 0.2% under D1 |
| Comb U minus D zero, below 2% | Not met: -2.3% [-3.1, -1.5] |
| U minus S and D minus S within 3% | U met (+1.1%); D not met (+3.4%) |
| No arm better than untouched | Not met under D3 (independent substrate: +2%) and in the comb (D role: +3.4%) |

### 7. P09

P09 expects any value to be the avoidance of a loss. Under D1 that is what
is seen: no arm exceeds the untouched run, and destroying the relationship
costs pulses. Two arms do exceed the untouched run elsewhere: independent
substrate under D3, and windows with a scrambled downstream neighbour under
D2. In Kolchinsky and Wolpert's terms the value of those relationships is
negative: the pulses do better with a stranger's substrate, or next to a
neighbour unrelated to them. Neither is a case of information opening access
to supply; in both the intervention itself hands the pulses a richer or
steadier surrounding. They are consistent with the record being, close to
its makers, a record of what has already been eaten.

### 8. Checks on the machinery

- `models/M01-rd-spots/test_rd1d.py` passes, including: a state written at a
  switch instant, inside an interval and at a step that is not a frame time,
  then restarted, gives the same final-state checksum, later frames, time
  series and drive log as the uninterrupted run, for D0, D1, D3 and D2;
  substituting a state's own fields is the identity; masked substitution
  puts exactly the donor's values on exactly the masked cells.
- The modified binary reproduces the stored final-state checksum of I001's
  production run D1_s1 (41718c49eb8ec199), so the existing code path is
  unchanged.
- History 0, fork 1 of D1 (17 arms) was regenerated from `runs/configs.json`
  after the campaign: every arm's checksum and every stored pulse count and
  autocatalyst value are identical to the stored ones.

## Ablation

The interventions are the ablations; their shams are the twin arm and, for
the comb, the mirror role. Observer removal: the restart tests include a
restarted run with frame output off, bit-identical to the uninterrupted run.

## Deviations

From the brief:

- Intervention 3 is not the brief's example (the same levels imposed region
  by region at the moment of arrival). That version keeps a precursor, in the
  adjacent region, and changes the kind of drive. The comb keeps each
  window's feed exactly and removes its relation to one neighbour. Decided in
  the pre-registration.
- "A different drive stream from that moment" is implemented and tested but
  was not used as an arm, because its effect is exactly zero for these
  drives. The drive intervention substitutes the fields under A's drive,
  which is the same comparison with the future drive shared between arms.
- No figures; tables only.

From the pre-registration:

- The D0 calibration failed as written. Following the pre-registered rule I
  looked for the cause before reporting anything: `runs/configs_d0x.json`,
  24 further histories, drive arms only, not pre-registered. Described above.
- `runs/run.py` was changed after the pre-registration commit (95234f0) and
  before the campaign was started: finished histories are cached so that an
  interrupted campaign resumes. The change is in commit fd4af32, made a few
  minutes after the campaign started. It does not touch what is simulated or
  measured.
- Added after the pre-registration, none changing a pre-registered estimate:
  `analysis/summarise.py` (the tables quoted here, and the bootstrap of the
  explained share); per-history values kept in `results.json`;
  `analysis/fit_course.py` (post hoc description of the time course and of
  the dependence on r).
- The interpretation of a non-zero U minus D departs from what the
  pre-registration said it would mean. The reasons are measured and given in
  result 4; a reviewer should weigh whether they suffice.
- The session was interrupted by a server restart after the model changes
  were committed and before any other run. Nothing was lost.
- For a few seconds at a time a short analysis process ran beside the two
  simulation processes.

## Candidate principle

None of these is a principle: one model, one parameter set.

C1. In a driven medium whose supply follows a Markov process, the persistence
of self-organised consumers depends on their relationship to the supply only
through how well their present arrangement matches the present supply.
Destroying the match costs a number of consumers set by the size of the
mismatch, quickly (consumers in excess die within a few decay times) and for
long (the shortfall is made up only at the rate of reproduction). Standing:
the first sentence is exact and is K01 and K02 applied to viability; the
second is measured here.

C2. The trace that consumption leaves in the medium contributes to the
persistence of the consumers only within a few consumer widths, by about a
hundredth of their number, with a sign that depends on whether the occupied
regions are full. The part of the trace specific to which consumers were
where has no measurable value. Standing: measured in one model.

C3 could not be stated: the test of advance information did not isolate it.

## Attempted derivation

Full text in `theory/I002-value-of-a-relationship.md`; section 6 there gives
the comparison. In brief: the exact part (section 1) held in both zero cases.
The estimate of the drive effect got the mismatch right (predicted a
quarter of the regions each way and a prefactor of 0.36; measured 18 to 19
pulses of 58 each way, 0.32), the sign, the time of the largest deficit and
the lineage survival, and got the size and duration wrong by about half,
because it assumed regrowth starts at once. Measured regrowth does not start
for about 100 time units and is half complete at 326. The record estimate
had the wrong mechanism near the pulses and was three to five times too
large. The argument that U minus D is zero by reflection failed. Reflection
exchanges the two seams only if the pattern's direction is reversed as well;
the argument took the remaining asymmetry to be second order, and it is not.

## Relation to what was already known

Restated, not new:

- That a Markov drive without feedback can matter to a system's future only
  through its present state (K01, K02). The zero under D3 at a switch instant
  and the full recovery by level matching are confirmations of a theorem.
- That a perturbation should be compared with a matched sham (K12, K16). The
  twin arm is that template applied to a field.
- The definition of the measured quantity (Kolchinsky and Wolpert 2018),
  including that it can be negative.
- That consumers in M01 leave a depletion record (P08) and that the feed's
  future is present upstream under D2 (P07).
- P09's expectation of loss avoidance, which holds for the main effect.
- KL09 and alert A10 (cells following a gradient they make use only the
  front; the depleted interior carries no cue) are echoed by result 3: only
  the substrate within a few length units of a pulse matters.

New in this record, as far as the ledgers and notes in this repository go:

- A measured value of a self-organised subsystem's relationship to its
  environment, with the perturbation controlled by a twin: 20% of the pulse
  number under D1, with its time course.
- A measured decomposition showing that this value is entirely coarse
  tracking of the present supply.
- A measured value of the substrate record, small, short-ranged and of
  drive-dependent sign, and a null with a 0.2% detection limit for the part
  specific to a run's own pulses.
- A measured failure of a mirror-symmetry argument for the travelling drive,
  and the observation that decoupling neighbouring stretches of supply raises
  the pulse number.

## Novelty

Within the repository: `knowledge/gaps.md` (rank 1), `knowledge/Q2.2.md`
(open items 3 and 4) and `knowledge/Q3.2.md` (open item 2) record that no
function test had been made on a self-organised subsystem. This is the
first. The nearest noted works are Bartlett and Louapre 2022 (Gray-Scott
spots with a designed memory chemistry, survival under a toxin; eight runs,
no twin control) and Kolchinsky and Wolpert 2018 (the definition, one small
food-seeking example).

Outside the repository: not checked. This iteration was run without web
access, so I made no literature search. Interventional tests of how
reaction-diffusion spots respond to changed feed are a large literature and
the D1 result in particular (spots starve when moved to poorer feed) is
unlikely to surprise anyone in it. What may be new is the framing as a value
of information with a twin control and the tracking decomposition. A
literature request should check this before any claim of novelty is made.

## What it does not show

- Standard: existence, one model, one parameter set, one dimension. The
  timescales that set the size of every effect were fixed by hand in I001.
- Nothing here is prediction. Results 1 and 2 are tracking by theorem. Result
  3 is, by the same theorem, a relation to the drive's present state held in
  the substrate. Result 4 did not isolate advance information.
- Not tested: a drive with hidden state, the only temporal drive under which
  memory beyond the present could have value; D2h, the slower travelling
  pattern of I001 where the horizon was longer; the record under D2; any
  dependence on noise level, feed contrast or switch interval; the time depth
  of the record (twins that diverged recently against twins that diverged
  long ago); forks at other phases of the interval under D1.
- The twin shares the drive, so its record is partly the same record: both
  runs' pulses sit in the same regions. "No value of the own-specific
  record" means no value beyond what a statistically equivalent record under
  the same drive supplies.
- Record substitution changes the amount of substrate on the ring. The twin
  controls for that only on average and only in so far as the twin's far
  field resembles the run's own.
- Intervals: histories are independent, forks within a history are averaged
  first. Eight primary contrasts were fixed in advance; the many secondary
  numbers quoted carry unadjusted 95% intervals and some will exclude zero by
  chance.
- No statement about free energy, work or gain (D015, C8).

Things I am unsure about:

- Whether the slight positive lean of the D0 contrast (20 of 30 differences
  positive, pooled +0.75% [-0.4, +1.9]) is chance. Exchangeability says it
  must be; I found no asymmetry between the twin and the independent run in
  the code.
- Why a seam downstream raises the pulse number three times more than a seam
  upstream.
- Whether the sign change of the record effect between D1 and D3 is the
  full-against-unfilled difference I suggest. It was not tested.
- Whether the departure from the pre-registered reading of U minus D is
  justified.

## Suggested next question

1. Before anything is built on result 4: rerun the comb with the
   pattern's direction reversed in half the forks, so that the two seams
   exchange roles, and with a control that pins a boundary without removing
   any relation (a strip of fixed feed). That separates direction, seam and
   relation. Under D2h, where the lead is longer, the same test has more
   room.
2. A temporal drive with hidden state (for example a second-order chain) is
   the smallest change that lets memory beyond the present have value for
   persistence. The method of this iteration applies unchanged: substitute
   fields from a history that agrees on the present state and differs on the
   hidden one.
3. For self-reinforcement in M01, the quantity available is the record
   effect of result 3. Its sign depends on whether occupied regions are
   full, which suggests asking whether a record can ever raise the
   persistence of those who come after its makers, in a regime where
   regions are being colonised.
