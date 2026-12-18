---
id: I002
date: 2026-12-18
question: Q2.2 (with Q3.2 item 2)
scope: physics-alone
standard: existence
models: [M01@d834644]
seeds: [D0: 20001-20053, D1: 21001-21113, D3: 23001-23113, D2: 22001-22113, D0x (post hoc): 24001-24233, D1s (post hoc, after review): 28001-28113]
status: run
verdict: pending
---

# Report: function in M01

Revised on 2026-12-18 after the independent review (`review.md`). The
measurements are unchanged. Three of the four readings were narrowed and one
run was added. "Changes after review" at the end lists what was changed and
where; the first version of this report is commit 801da88.

Every number comes from `analysis/out/summary.md` (tables T1 to T4, written
by `analysis/summarise.py`), `analysis/out/fit.md` (post hoc description),
`analysis/out/after_review.md` (quantities the review asked for, written by
`analysis/after_review.py`) or `analysis/out/results.json`, unless it is
marked as the reviewer's, in which case it comes from `review/outputs/`.
`run_all.sh` regenerates all of the builder's numbers. Brackets are 95%
intervals over independent histories (Student t; 12 histories, 6 for D0, 24
for its extension). "B" is the half-width of the Bonferroni interval for the
eight primary contrasts. Percentages are of the comparison arm's pulse count
in the same time window. "Measured" and "interpretation" are kept apart.

Words used below. A *fork* is a saved state of a run. Every *arm* is a
continuation of the same run A from a fork, with the same drive and noise
from then on, and with fields substituted at the fork. The *twin* is a
separate run under the same drive realisation with other noise; fields taken
from it are the sham. The *independent* run is under another realisation of
the same drive law. The effect of interest is always independent minus twin.
Its negative is the *value of the relationship* in the sense of Kolchinsky
and Wolpert (2018). *Lineage survival* to H is the share of the pulses
present at the fork that still have a descendant H time units later. D0 is
the constant drive, D1 the Markov switching drive (a region keeps its level
with probability 0.9 at each switch), D3 the unstructured switching drive
(every level redrawn at each switch), D2 the travelling pattern.

## Short answer to the brief

1. Measured. Under the Markov drive D1, pulses persist less well when the
   fields are continued under a drive realisation that did not shape them:
   20% fewer pulses over the first 200 time units ([-26, -14], B 9.4), and
   lineage survival to 200 of 0.65 against 0.88. Persistence in M01 does
   depend on the relationship between the fields and the drive.
2. What that relationship is. Measured: at least about four fifths of the
   effect is the match of pulse density to the present feed level, region by
   region. Fields from the independent history, rearranged so that each
   region's fields come from a region at the same present level, do as well
   as the twin (+1.5% [-4.1, +7.1]); the share of the deficit this explains
   is 1.08 [0.85, 1.45], so a remainder of up to a fifth would not have been
   seen. Exact: under D1 and D3 nothing beyond the relation to the drive's
   present state can have value (K01, K02). Measured: the value exists only
   because that level persists. At a switch instant, where the fields match
   the levels that have just ended, it is zero under D3 (+0.4%
   [-4.3, +5.1]) and -21.8% [-27.9, -15.8] under D1 in my post hoc run (the
   reviewer's own run gave -13.2% [-19.7, -6.6]; all 20 histories together
   -18.6% [-23.3, -13.8]). By the programme's definition this is predictive
   information with a value, of the weakest kind: a forecast by persistence,
   which coincides with reaction to the present level. No value beyond what
   reaction to the present gives was found, and none is possible under these
   drives.
3. Measured. The present substrate field contributes a little. Replacing the
   substrate of the whole ring with that of an independent history, against
   the twin's, changes the pulse count by -1.5% [-2.3, -0.7] under D1 and by
   +2.0% [+1.4, +2.6] under D3. The arms that keep a neighbourhood around
   each pulse give effects of the same size that shrink with the radius
   kept, but they are not clean: there the independent donor leaves 14 to
   23% less substrate on the ring than the twin donor. No arm tested whether
   any of this is a record of the past. A donor under the same drive whose
   pulses are in unrelated positions (the reviewer's run) leaves the pulse
   count where the twin leaves it (+0.01% [-0.29, +0.31]): the part of the
   substrate field specific to where a run's own pulses are has no
   detectable value for pulse number, with a detection limit of 0.3%.
4. Advance information under the travelling drive D2: inconclusive. The
   pre-registered contrast, upstream-scrambled minus downstream-scrambled,
   is -2.3% [-3.1, -1.5] (B 1.2), against the prediction of zero. It cannot
   be read as a value of advance information in either direction, because
   scrambling a neighbour also creates a stationary boundary between
   unrelated stretches of feed, and such a boundary raises the pulse number
   next to it by about half once the population has adjusted (the ring's own
   seam, review). What can be stated is a bundled result: the relation
   between a stretch and its neighbours under the travelling drive, taken as
   a whole, has a negative value. Pulses are more numerous where neighbouring
   stretches of supply are unrelated (a fifth fewer pulses under D2 than
   under D3, with identical statistics of the feed at every point). This
   bundles advance information with present spatial coherence and cannot be
   divided between them here.

Interpretation. Function in M01, in the reading D015 allows, exists in the
weakest form the root admits. The arrangement of pulses holds information
about the feed's near future, because the feed persists, and their number
depends on it. The information is held by the density of pulses in each
region, not by any pulse; it is acquired by differential death and division;
and it is worth exactly what reaction to the present level is worth. Nothing
here is anticipation. The two places where anticipation was possible gave no
usable answer (the travelling drive) or no test (the substrate as memory).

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
  because its effect is exactly zero; the drive effect was expected in
  advance to be a relation to the present state only; the level-matched arm
  measures how coarse that relation is; D3 at a switch instant is used as a
  zero with realistic scatter.
- **P08.** The substitution arms test whether the substrate away from pulses
  matters to them. They do not test whether it matters as a record of the
  past (result 3).
- **P09.** Pre-registered expectation: no arm better than untouched. See
  result 7.
- **Rule 7.** The restart facility changes no equation; masks are computed by
  the observer before a continuation starts.

## Result

### Calibration (T1; after_review.md, section D)

| Case | Independent minus twin, pulse count (0, 200] | Verdict |
| --- | --- | --- |
| D0, pre-registered, 6 histories | +1.41% [+0.24, +2.59] | fails the rule as written |
| D0, post hoc extension, 24 new histories | +0.59% [-0.81, +1.99] | passes |
| D0, the reviewer's 96 fresh histories (rule stated first) | -0.19% [-0.87, +0.49]; 46 positive, 50 negative | passes |
| D0, all 126 histories | +0.03% [-0.55, +0.61]; 66 positive, 60 negative | |
| D3 at a switch instant, 12 histories x 4 forks | +0.41% [-4.28, +5.10]; lineage survival to 200: 0.787 against 0.803, -0.016 [-0.043, +0.010] | passes |
| D0, substrate substitution, all radii | between -0.00% and +0.01%, intervals within 0.02% | passes, but see below |

The pre-registered rule said the method fails if the interval excludes zero
and the estimate exceeds 1%, and that nothing else is reported as a finding
until the cause is found. The D0 drive contrast met both conditions. Under D0
the twin and the independent run are exchangeable (they differ only in their
noise seed), so the expected difference is exactly zero and the candidate
cause was chance. Twenty-four further histories of mine and 96 of the
reviewer's, the latter under a rule stated before they ran, include zero; all
126 together give +0.03% [-0.55, +0.61]. The first six had a standard
deviation of 0.78 pulses where the population has 2.36 (reviewer), so their
interval was a third as wide as it should have been. The first result was a
chance exclusion and there is no bias.

What the constant-drive calibration does and does not protect:

- It tests the driver and nothing else. The two arms are exchangeable by
  construction, so a non-zero difference could only come from a fault in how
  the driver treats the two donors or seeds them. None was found.
- It says nothing about the substitution arms or the comb arms. Its scatter
  is the difference in frozen pulse number between two unrelated lattices,
  which does not enter those contrasts, and by the same token it gives them
  no protection.
- The pre-registered zero for the substrate substitution under D0 is empty at
  the two largest radii (2.7% of cells replaced at r = 4, none at r = 8) and
  is a lattice with no turnover at the others (lineage survival 1.000 in
  every arm).
- No zero with realistic scatter exists for the substitution arms or for the
  comb. For the substitution arms one would be a second twin as donor
  against the first; it was not run.
- The calibration that carries weight for the drive arms is D3 at a switch
  instant, which has turnover and resolves 4.7%.

### 1. Relationship to the drive (T1, T1b, T1c; after_review.md section E)

| Drive, fork | Twin count | Pulse count (0, 200] | Autocatalyst | Consumption | Lineage survival to 200 |
| --- | --- | --- | --- | --- | --- |
| D1, inside an interval | 57.8 | -20.1% [-26.2, -14.0] (B 9.4) | -19.4% [-24.1, -14.7] | -20.0% [-24.4, -15.6] | 0.649 against 0.880: -0.230 [-0.286, -0.175] |
| D1, switch instant (post hoc, after review) | 60.1 | -21.8% [-27.9, -15.8] | -20.0% [-24.5, -15.4] | -20.3% [-24.6, -16.0] | 0.665 against 0.899: -0.233 [-0.273, -0.193] |
| D3, inside an interval | 40.0 | -5.3% [-9.1, -1.5] (B 5.9) | -5.1% [-8.1, -2.1] | -4.9% [-7.8, -2.0] | 0.785 against 0.779: +0.006 [-0.021, +0.033] |
| D3, switch instant | 39.5 | +0.4% [-4.3, +5.1] | -0.6% [-4.5, +3.4] | -0.9% [-4.8, +3.0] | -0.016 [-0.043, +0.010] |
| D2, whole pattern | 32.2 | -0.4% [-15.3, +14.5] | -1.8% [-19.3, +15.8] | -1.9% [-19.8, +16.0] | 0.734 against 0.781: -0.047 [-0.128, +0.034] |

Time course under D1 inside an interval, pulse count: -4% [-15, +6] in
(0, 50], -27% [-33, -21] in (50, 100], -24% [-29, -20] in (100, 200], -17%
[-22, -13] in (200, 400], -8% [-12, -3] in (400, 600]. Frame by frame the
deficit is largest at t = 100 (16.0 +- 3.0 pulses of 57) and is 3.3 +- 2.5
at t = 600: it has not fully closed at the end of the continuation.

Under D3 inside an interval the deficit is -9.3% [-14.1, -4.5] in (50, 100]
and is not distinguishable from zero after 200. Its 95% interval excludes
zero and its Bonferroni interval does not; it was not a primary contrast.
Under D2 the design resolves only 15%, because pulse numbers under the
travelling drive differ widely between histories; this is a null with a poor
detection limit and says little.

Twin minus untouched under D1 is +0.8% [-0.6, +2.3]: replacing the fields by
the twin's costs nothing detectable. The twin is close to a copy of the run
it shams for (result 3), so this shows only that differences made by noise do
not matter.

**The value exists through the persistence of the level (post hoc).** A fork
at a switch instant separates the level in force from what follows it: the
twin's fields match the levels of the interval that has just ended, and
every level is redrawn at the fork. The rule for this run was committed
before it was made (`runs/posthoc_d1s.md`, commit bbbd940). The reviewer's
result was already known to me, so the run is a replication with fresh seeds
from the builder's driver and not a blind test.

| Fork | What the level in force will do | D3 (levels redrawn independently) | D1 (level kept with probability 0.9) |
| --- | --- | --- | --- |
| At a switch instant | redrawn now | +0.4% [-4.3, +5.1] | -21.8% [-27.9, -15.8] (12 histories, mine); -13.2% [-19.7, -6.6] (8, reviewer's); -18.6% [-23.3, -13.8] (all 20) |
| Inside an interval | certain for 50 more time units, then redrawn | -5.3% [-9.1, -1.5] | -20.1% [-26.2, -14.0] |

By the rule stated first, the reading is supported: the interval excludes
zero on the negative side. The time course has the same shape as inside an
interval: -8% [-17, +0] in (0, 50], -28% [-34, -23] in (50, 100], -25%
[-30, -20] in (100, 200], -17% in (200, 400], -8% [-11, -5] in (400, 600];
the excess of pulses in currently-low regions is gone within 100 time units
and the deficit in currently-high regions closes only afterwards.

So fields matched to the levels that have just ended are worth nothing when
those levels say nothing about the next ones (D3), and about a fifth of the
pulse number when each level is kept with probability 0.9 (D1). The value of
the relationship is the value of a forecast by persistence.

On the size within D1. I expected -16% (-12% to -20%), four fifths of the
inside-interval value. My twelve histories give -21.8%, as large as inside
an interval; the reviewer's eight give -13.2%. The two sets differ by more
than chance readily allows (Welch test on the per-history effects,
p = 0.015). Post hoc, most of that difference is accounted for by a quantity
whose expectation is zero: the difference in pulse number between the two
donors at the fork. It correlates at 0.91 to 0.97 with the per-history
effect, because the drive realisations of a history happen to have more or
fewer high regions. In the reviewer's eight histories the independent donor
held 4.1 more pulses than the twin at the fork, in my twelve 1.8 fewer. At
equal donor numbers the effect is -19.2% [-20.8, -17.7] at a switch instant
(all 20 histories) and -20.9% [-23.2, -18.5] inside an interval. So within
D1 the value at a switch instant is about nine tenths of the value inside an
interval and the two are not distinguishable (unadjusted, p = 0.67). The
dependence on persistence is shown by the comparison between the two drives
at each fork phase (zero against a fifth; 5% against 20%), not by the
comparison between fork phases within D1.

### 2. What the drive effect is (T2, fit.md, after_review.md section B)

Exact part. Under D1 and D3 the continuation depends on the past of the drive
only through its present state, so every drive effect is carried by the
relation between the fields and that present state (theory note, section 1).
Under D1 the present state is also the only predictor of the next levels.
The level-matched arm restores the relation to the present level, so it
restores all the predictive information there is. It can therefore test how
coarse the valuable relation is. It cannot test reaction to the present
against prediction: a predictive component that it could have failed to
restore does not exist under D1, by theorem, whatever the data.

Measured part, D1:

- Share of pulses that sit in regions whose feed is high just after the
  fork: twin 0.835 [0.804, 0.865]; independent 0.525 [0.474, 0.577]. For the
  level-matched arm the figure at the fork (0.781) is depressed by pulse
  fragments (below); 20 time units later it is 0.838 against the twin's
  0.848.
- At the fork the independent arm has 18.1 pulses too few in currently-high
  regions and 19.0 too many in currently-low ones, of 57.8. The excess in low
  regions is unchanged for 30 time units, then collapses: half gone by t = 46,
  +1.1 left at t = 100. The deficit in high regions does not start to close
  until about t = 100 and is half closed at t = 326. The loss is fast deaths
  where there are too many pulses and slow regrowth where there are too few.
- Lineage survival to 200 of pulses in currently-low regions: 0.407 in the
  independent arm against 0.885 in the twin (-0.478 [-0.528, -0.428]). In
  currently-high regions: 0.886 against 0.880. A pulse in a low region
  survives as well as any other if the density around it was set by that low
  feed; it dies if the density was set by a high feed. The information is
  held by the density of the region, not by the pulse, and nothing a pulse
  does acquires it: the population gets it by differential death and
  division.
- Level-matched minus twin: +1.5% [-4.1, +7.1] in pulse count, +1.3% in
  autocatalyst, +1.2% in consumption. Shuffled minus twin: -19.2%
  [-26.5, -11.8]. Independent minus shuffled: -0.9% [-3.3, +1.5], so seams
  alone do nothing to the count. This holds although the level-matched arm
  destroys every correlation of pulse positions with the twin's.
- Share of the deficit explained by matching the present level of each
  region: 1.08 [0.85, 1.45] for the count, 1.07 [0.90, 1.34] for the
  autocatalyst, 1.06 [0.90, 1.33] for consumption. What the interval
  supports is "at least about four fifths". Level-matched minus twin is +0.9
  pulses [-2.3, +4.1] against a deficit of 11.1, so a remainder of up to 21%
  of the deficit (15% by the bootstrap of the ratio) would not have been
  seen. The pre-registered tolerance was 3% of the count; the interval is
  +-5.6%, wider than the tolerance.

Correction on lineage survival. The first version of this report said that
lineage survival was the one measure the level-matched arm did not restore
(0.796 against the twin's 0.880) and attributed that to pulses cut or
crowded at seams being replaced by divisions. That reading was wrong.
Transplanting region by region cuts pulses at region edges, and each piece is
counted as a pulse present at the fork: the level-matched arm has 64.8
"pulses" at the fork and 59.1 twenty time units later, the shuffled arm 65.9
and 61.4, against 57.8 for the twin and 58.7 for the independent arm. If the
extra pieces end at once and everything else survives as in the twin, the
stored figure would be 0.880 x 57.8 / 64.8 = 0.785 (0.802 if the count at
t = 20 is used for the pieces that are pulses); it is 0.796. The same
arithmetic for the shuffled arm against the independent one gives 0.579 to
0.605; it is 0.589. The differences in lineage survival in the transplant
arms are a counting artefact and are not evidence of anything left over. The
pulse count over (0, 200] is inflated by a fraction of a per cent at most
from the same cause.

Under D3 the same decomposition is undetermined (share 0.84 with an interval
from -4.5 to +7.0), because the effect itself is small.

### 3. The present substrate field (T3, fit.md, after_review.md section A)

The pre-registration called this intervention "record substitution". No arm
separates the past from the present: what is replaced is the present
substrate field, which follows the present feed level and the present pulses
within 10 to 100 time units. There is no substrate-only analogue of the
level-matched arm and no donor that shares the present and differs in the
past. So nothing below is a test of memory, and whether any of the effect is
a record in the sense of P08 is open.

**The clean contrast: the whole ring.** With no neighbourhood kept, the two
donors leave the same amount of substrate on the ring (D1: 0.399 and 0.402;
D3: 0.486 and 0.499), so each side keeps its own statistics and only the
relation is removed. The pulses are the same in both arms.

| Drive | Independent minus twin, pulse count (0, 200] | Consumption | Lineage survival to 200 | Histories with a positive difference |
| --- | --- | --- | --- | --- |
| D1 (primary), untouched count 57.4 | -1.47% [-2.27, -0.67] (B 1.23) | -1.53% [-2.18, -0.88] | -0.025 [-0.037, -0.014] | 1 of 12 (reviewer) |
| D3 (secondary), untouched count 39.5 | +2.03% [+1.42, +2.64] | +1.53% [+0.91, +2.15] | +0.012 [+0.006, +0.019] | 12 of 12 (reviewer) |

Under D1 the effect does not fade within 600 time units (-1.8% [-2.9, -0.7]
in (400, 600]); autocatalyst rises at first (+5.7% [+3.8, +7.6] in (0, 50])
and pulse number then falls and stays lower. Under D3 it fades (+0.5%
[-0.4, +1.4] in (400, 600]). So the present substrate's relation to the
pulses and the drive is worth one to two per cent of the pulse count, with a
sign that depends on the drive.

**The masked arms are not clean.** With a neighbourhood of radius r kept
around each live pulse, the two donors put different amounts of substrate on
the ring, because the cells far from a run's pulses are where its substrate
is high and an unrelated field is at the ring's average there.

| r kept | Cells replaced (D1) | D1, mean substrate after substitution: twin donor, independent donor, difference | D1: independent minus twin, pulse count (0, 200] | D3: difference in mean substrate between donors | D3: independent minus twin, pulse count |
| --- | --- | --- | --- | --- | --- |
| none (whole ring) | 100% | 0.399, 0.402, +1.8% [-7.7, +11.2] | -1.47% [-2.27, -0.67] (B 1.23) | +2.7% [-0.8, +6.2] | +2.03% [+1.42, +2.64] |
| 0 | 74% | 0.390, 0.330, -14.5% [-21.6, -7.5] | -1.47% [-2.16, -0.78] (B 1.06) | -6.6% [-9.9, -3.2] | +1.89% [+1.21, +2.56] |
| 1 | 60% | 0.389, 0.305, -20.8% [-26.7, -15.0] | -1.36% [-1.91, -0.81] (B 0.85) | -10.4% [-13.7, -7.1] | +1.16% [+0.40, +1.92] |
| 2 | 51% | 0.388, 0.296, -23.2% [-28.4, -18.0] | -1.00% [-1.32, -0.68] (B 0.49) | -12.6% [-15.8, -9.4] | +0.66% [-0.15, +1.47] |
| 4 | 43% | 0.386, 0.296, -22.8% [-27.5, -18.2] | -0.41% [-0.65, -0.18] (B 0.36) | -14.1% [-16.9, -11.3] | +0.08% [-0.53, +0.68] |
| 8 | 27% | 0.386, 0.314, -18.2% [-22.1, -14.3] | -0.16% [-0.31, -0.01] (B 0.23) | -11.0% [-13.2, -8.9] | -0.12% [-0.39, +0.15] |

At r of 0 and more, independent minus twin is therefore the effect of
removing a seventh to a quarter of the substrate (under D1; 7 to 14% under
D3) from the places where it had accumulated, together with a richer near
field at small r. These rows are reported as measured: by the pre-registered
rule the D1 intervals exclude zero up to r = 4, and the count effect falls
with r roughly as exp(-r/3.8) (post hoc fit). They are not values of a
relationship in the sense of the definition, and the claim of result 3 rests
on the whole-ring row.

**What the twin is, and what that does to the sham.** The twin is close to a
copy of the run. Under D1, 78% of a run's pulse cells are pulse cells in its
twin (30% in the independent run), the median distance from a pulse to the
nearest pulse of the twin is 0.4 length units (3.7 for the independent run),
and the substrate fields correlate at 0.85 (0.07); under D3, 64%, 0.6 length
units and 0.66 (reviewer, `review/outputs/twin_overlap.out`). All runs start
from the same 16 pulse positions and the noise is weak, so the drive's
history fixes where pulses are. Two consequences:

- The sham does not make the same kind of change as the intervention. The
  twin's substrate already has its dips where the run's pulses are. The step
  in substrate created at the edge of the kept neighbourhood is 0.05 to 0.07
  with the twin donor and 0.26 to 0.30 with the independent donor under D1
  (0.10 to 0.13 and 0.27 to 0.32 under D3; reviewer,
  `review/outputs/substrate_profile.out`). The mismatch between pulses and
  the substrate around them is present in one arm and nearly absent in the
  other.
- Twin minus untouched (within 0.2% at every radius under D1) compares a
  run's substrate with a near copy of it. It shows that the differences made
  by noise do not matter. It cannot test the part of the substrate field
  that is specific to where a run's own pulses are, and the first version of
  this report was wrong to rest that statement on it.

**The part specific to a run's own pulse positions.** The evidence is the
reviewer's run (rule R5 of `review/prestated.md`, stated before the run with
the opposite expectation; outputs in `review/out/`). For the 12 production
histories of D1, a third run C under the same drive realisation was started
from 13 pulses instead of 16 with another noise seed. Its pulses share 55% of
the run's pulse cells (twin 79%, independent 30%) and the step it makes at a
mask edge is 0.12 to 0.15, twice the twin's and half the independent
donor's. C-donor minus twin-donor, pulse count over (0, 200]: +0.01%
[-0.29, +0.31] for the whole ring, -0.09% [-0.38, +0.21] at r = 0, -0.07%
[-0.24, +0.11] at r = 2; lineage survival to 200 within 0.006. The
autocatalyst does respond for the whole ring: +2.3% in the first 50 time
units, +0.5% [+0.2, +0.9] over 200. Pulses take up the undepleted substrate
put next to them and their number does not change. So the part of the
substrate field tied to where a run's own pulses are has no detectable value
for pulse number, with a detection limit of 0.3% of the count, and a
short-lived effect on the amount of autocatalyst. It also follows that the
independent donor's effect is not a mismatch of positions or an artefact of
steps of this size: it comes from substrate that belongs to regions at
another level and density.

Interpretation. The reviewer's substrate profile supports the mechanism
suggested in the first version: close to a run's pulses an unrelated
history's substrate is richer (by 0.12 to 0.26, at both feed levels), and
beyond 2 length units in high regions and 8 in low ones it is poorer (by 0.1
to 0.6). Why the net sign differs between D1 and D3 (my suggestion: regions
are full under D1 and not under D3) is untested. By the exact statement of
result 2 the whole-ring effect is again a relation to the drive's present
state, held in the substrate.

### 4. Advance information under the travelling drive (T4; after_review.md section C)

12 histories x 8 forks, 30 windows of 25 length units per fork, each window
observed in every role with its own feed identical. Roles: U, the window
upstream of it follows an independent sequence; D, the window downstream of
it does; S, a window two away does; X, the window itself does. S is
indistinguishable from the untouched run (+0.01% [-0.01, +0.03]).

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
+9.1% [+7.7, +10.5] for D, reaching +4.4% and +15.8% in (300, 400].

**The ring's own seam.** The travelling pattern enters the ring at x = 0. In
every untouched run the first window therefore has an upstream neighbour
unrelated to what will arrive, and the last window a downstream neighbour
unrelated to what has left. These are the comb's roles U and D, in place
since time zero, with no intervention. The pre-registration excluded these
two windows from the comb analysis and I did not look at them; the reviewer
did (rule R3, stated first), and `after_review.py` reproduces the numbers
from the untouched arms (12 histories, 8 forks, time average over 400):

| Pulses per window | Whole window | 10 units next to the seam | 10 units on the far side |
| --- | --- | --- | --- |
| Interior windows (2 to 29) | 0.97 | 0.41 (upstream side), 0.36 (downstream side) | |
| First window (role U since time zero) | 1.21: +25% [+7, +42] | 0.64: +55% [+31, +80] | +5% [-21, +30] |
| Last window (role D since time zero) | 1.28: +32% [+12, +52] | 0.57: +58% [+17, +99] | +13% [-9, +35] |
| First minus last | -8% [-33, +17] of the interior value | | |

The whole pattern tells the same story. With identical statistics of the
feed at every point, the untouched D3 runs, which have a stationary boundary
at every region edge, hold 39.5 pulses, and the untouched D2 runs, which
have none away from the seam, hold 31.7: a fifth fewer. I001's base counts
show the same difference (29.9 against 39.5); neither report remarked on it.

Reading (the reviewer's, which I accept; the mechanism is untested). A
stationary boundary between two stretches whose levels are independent
raises the pulse number next to it by about half, on either side, once the
population has had time to adjust. The likely reason is that a pulse near
such a boundary draws on two independent supplies, which are both low a
quarter of the time and not half. This is a property of the present spatial
structure of the supply. The comb's U and D effects are the first 400 time
units of an adjustment that ends four to twelve times higher. The
pre-registered contrast between them is a difference in how fast the two
sides adjust; at stationarity the two sides are not distinguishable (-8%
[-33, +17]), though that interval is too wide to say they are equal.

What follows.

- The upstream scramble does two things at once: it removes the precursor,
  and it creates a stationary boundary whose eventual effect is about +50%
  next to the seam. Any value of advance information of the size expected
  (the theory note: below 2%) is a small fraction of that confound. The
  pre-registered reading, that a non-zero U minus D means advance
  information matters, is not supported.
- Withdrawn: the first version of this report said that removing the
  upstream relation "did not lower persistence" and called the test
  "negative in the narrower sense", on the argument that U minus S showed no
  loss in the first 100 time units, when the first unannounced arrivals
  reach every point of a window. Both the claim and the argument are
  withdrawn. U minus S is the sum of a gain from the seam and whatever is
  lost with the precursor, and the first term is not known for the upstream
  side. And the argument was wrong about the timing: at every fork the
  pattern's blocks coincide with the comb's windows, so the block that
  enters a window during the first 100 time units sat in the upstream window
  at the fork, and the substrate next to the seam had already been under it
  for up to 40 time units. The first arrival is announced in both arms for
  cells near the seam; the first fully unannounced arrival comes after 100;
  and only cells within one transport length of the seam (5 to 10 of 25
  length units) ever lose their precursor. The early window is where the two
  hypotheses differ least.
- The test is inconclusive about advance information, in either direction.
- The bundled result. By the definition this report adopted there is a
  definite result: the value of the relation between a stretch and its
  neighbours under the travelling drive, taken as a whole, is negative and
  large (D2 against D3: a fifth of the pulse number; the ring's seam: 25 to
  32% more pulses per window). Pulses do better when neighbouring stretches
  of supply are unrelated. That statement bundles advance information with
  present spatial coherence and cannot be divided between them here.

### 5. Viability measures against each other

Pulse count, total autocatalyst and consumption agree in sign and nearly in
size in every contrast except two: the first 50 time units of the whole-ring
substrate substitution, and the reviewer's donor with unrelated pulse
positions, where autocatalyst responds and pulse number does not. Lineage
survival counts pulse fragments in the transplant arms (result 2) and is not
comparable between those arms and the others.

### 6. Pre-registered predictions against outcomes

| Prediction | Outcome |
| --- | --- |
| D0 zero | Failed the rule as written with 6 histories; zero with 24 more and with the reviewer's 96 (see Calibration) |
| D3 at a switch instant zero | Met: +0.4% [-4.3, +5.1] |
| D1 drive, count (0, 200]: -13% (-8 to -18) | Not met in size: -20.1% [-26.2, -14.0]. Sign met. The interval overlaps the range |
| Largest deficit -16% (-10 to -22) near t = 90 (60 to 150) | Time met (t = 100). Size not met: -28% |
| Count (400, 600]: -3% (-1 to -6) | Not met: -7.8% [-12.5, -3.2] |
| Consumption (0, 200]: -8% (-4 to -13) | Not met: -20.0% [-24.4, -15.6]. Consumption fell as much as the count |
| Lineage survival to 200: -0.25 (-0.15 to -0.35) | Met: -0.230 [-0.286, -0.175] |
| Level-matched within 3% of twin | The estimate is within it (+1.5%); the interval (+-5.6%) is wider than the tolerance, so the prediction is not confirmed at the stated precision |
| Shuffled equals independent within 3% | Met for the count: -0.9% [-3.3, +1.5] |
| D3 inside an interval: -6% (-3 to -10) | Met: -5.3% [-9.1, -1.5] |
| D2 whole pattern: -3% to -10% | Not testable: resolution 15% |
| D1 substrate substitution at r up to 2: -1% to -5%; timescale estimate -5% | In the range, at its low end: -1.0% to -1.5%. The timescale estimate is three to five times too large. Only the whole-ring arm is a clean contrast |
| Effect falls with a length scale of 5 to 10 | Not met: about 4 for the count, in arms that are not clean |
| Twin minus untouched within 1% | Met: within 0.2% under D1; but the twin is nearly a copy of the run |
| Comb U minus D zero, below 2% | Not met: -2.3% [-3.1, -1.5] |
| U minus S and D minus S within 3% | U met (+1.1%); D not met (+3.4%) |
| No arm better than untouched | Not met under D3 (independent substrate: +2%) and in the comb (D role: +3.4%) |
| Post hoc, stated before the run: D1 at a switch instant non-zero and negative; size -16% (-12 to -20); lineage survival lower by about 0.18 | Non-zero and negative: met. Size: -21.8% [-27.9, -15.8], just outside the range, the interval overlapping it; all 20 histories with the reviewer's, -18.6%. Lineage survival -0.233 [-0.273, -0.193], larger than expected |

### 7. P09

P09 expects any value to be the avoidance of a loss. Under D1 that is what
is seen: no arm exceeds the untouched run, and destroying the relationship
costs pulses. Two arms do exceed the untouched run elsewhere: independent
substrate under D3, and windows with a scrambled neighbour under D2. In
Kolchinsky and Wolpert's terms the value of those relationships is negative:
the pulses do better with a stranger's substrate, or next to a neighbour
unrelated to them. Neither is a case of information opening access to
supply; in both the intervention itself hands the pulses a richer or
steadier surrounding.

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
- The reviewer regenerated ten further histories bit for bit, reran the
  analysis to byte-identical files, and wrote independent restart checks
  (52 of 52 pass).

## Ablation

The interventions are the ablations; their shams are the twin arm and, for
the comb, the mirror role. The review showed the limits of both shams: the
twin is nearly a copy of the run (result 3), and the two comb roles differ
in how fast a seam's effect builds up (result 4). Observer removal: the
restart tests include a restarted run with frame output off, bit-identical
to the uninterrupted run.

## Deviations

From the brief:

- Intervention 3 is not the brief's example (the same levels imposed region
  by region at the moment of arrival). That version keeps a precursor, in the
  adjacent region, and changes the kind of drive. The comb keeps each
  window's feed exactly and removes its relation to one neighbour. Decided in
  the pre-registration. The review showed that the comb also changes the
  present spatial structure of the feed.
- "A different drive stream from that moment" is implemented and tested but
  was not used as an arm, because its effect is exactly zero for these
  drives. The drive intervention substitutes the fields under A's drive,
  which is the same comparison with the future drive shared between arms.
- The brief asked the report to call dependence on where the feed is
  currently high "tracking, not prediction". After the review and on the
  assessor's instruction the report says instead what kind of predictive
  information it is and where its value comes from (results 1 and 2).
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
- Added after the review: `runs/configs_d1s.json` with its rule in
  `runs/posthoc_d1s.md` (D1 at a switch instant, 12 fresh histories, post
  hoc); `analysis/after_review.py`, including a post hoc adjustment of the
  switch-instant effect for the donors' pulse numbers at the fork.
- The seeds in the pre-registration's header start at 20000, 21000 and so
  on; the seeds used start one higher, because the driver adds 1. The header
  of this report is right.
- Lineage survival in the shuffled and level-matched arms counts fragments
  of pulses cut at the transplant seams as pulses present at the fork
  (result 2). The pre-registered definition did not foresee this.
- A non-zero U minus D is not read as the pre-registration said it would be
  (result 4).
- The session was interrupted by a server restart after the model changes
  were committed and before any other run. Nothing was lost.
- For a few seconds at a time a short analysis process ran beside the two
  simulation processes.

## Candidate principle

None of these is a principle: one model, one parameter set.

C1. In a driven medium whose supply follows a Markov process, the persistence
of self-organised consumers depends on their relationship to the supply only
through the relation of their present arrangement to the present state of
the supply process. That state matters only as a forecast of what follows:
the relationship has value only in so far as the present level will last,
none when the present level says nothing about the next, and here about a
fifth of the consumers' number when it is kept with probability 0.9. The
valuable relation is coarse, the match of consumer density to the level of
supply place by place; it is held by the population and not by any consumer,
and is acquired by differential death and reproduction. Destroying it costs
a number of consumers set by the size of the mismatch, quickly (consumers in
excess die within a few decay times) and for long (the shortfall is made up
only at the rate of reproduction). This is predictive information with a
value, of the kind that reaction to the present supplies in full. Standing:
the first sentence is exact and is K01 and K02 applied to viability; the
rest is measured here.

C2. The present state of the medium around self-organised consumers, in its
relation to them and to the supply, is worth about a hundredth of their
number, with a sign that depends on the drive. The part of it tied to where
those particular consumers are has no measurable value for their number.
Standing: measured in one model; the first sentence for a whole-system
scramble only; the second on the reviewer's run, limit 0.3%. Whether any of
it is memory was not tested.

C3. Under a supply pattern that travels, the relation between neighbouring
stretches of supply, taken as a whole, has a negative value for the
consumers: they are more numerous where neighbouring stretches are
unrelated. Standing: measured in one model as a bundled quantity; the part
due to advance information is not separated from the part due to present
spatial coherence.

## Attempted derivation

Full text in `theory/I002-value-of-a-relationship.md`; sections 6 and 7
there give the comparison and the corrections after review. In brief: the
exact part (section 1) held in both zero cases. The estimate of the drive
effect got the mismatch right (predicted a quarter of the regions each way
and a prefactor of 0.36; measured 18 to 19 pulses of 58 each way, 0.32), the
sign, the time of the largest deficit and the lineage survival, and got the
size and duration wrong by about half, because it assumed regrowth starts at
once. Measured regrowth does not start for about 100 time units and is half
complete at 326. The estimate for the substrate had the wrong mechanism near
the pulses and was three to five times too large. The argument that U minus
D is zero by reflection failed, and more basically it considered only what a
single pulse can do within the lead and missed that a stationary boundary
changes how many pulses a stretch holds. What the note did not say, and the
review supplied, is that the value under D1 exists only through the
persistence of the level.

## Relation to what was already known

Restated, not new:

- That a Markov drive without feedback can matter to a system's future only
  through its present state, and that prediction of such a drive is memory
  of its present relayed through its own statistics (K01, K02; I001). The
  zero under D3 at a switch instant and the recovery by level matching
  confirm a theorem. That the value exists only through persistence is the
  same statement read for viability.
- That pulses are more numerous where the feed is high, die when the feed
  under them falls and are replaced slowly (I001's densities; the theory
  note's section 2, written before the runs). The existence and sign of the
  D1 effect restate them.
- That a perturbation should be compared with a matched sham (K12, K16).
- The definition of the measured quantity (Kolchinsky and Wolpert 2018),
  including that it can be negative.
- That consumers in M01 leave a depletion pattern (P08) and that the feed's
  future is present upstream under D2 (P07).
- That D2 holds fewer pulses than D3 at equal local statistics: visible in
  I001's base counts. The comb's seam effect is that difference, one edge at
  a time.
- P09's expectation of loss avoidance, which holds for the main effect.

New in this record, as far as the ledgers and notes in this repository go:

- A measured value of the relation between a self-organised structure's
  arrangement and its drive, with a twin control and its time course, zero
  where the drive does not persist and about a fifth of the pulse number
  where it does.
- The demonstration that the densities of regions carry at least about four
  fifths of it.
- The size and sign of the present substrate's contribution, and a null
  with a 0.3% limit for the part tied to a run's own pulse positions (the
  reviewer's run).
- The effect of a stationary boundary between unrelated stretches of supply,
  and the negative bundled value of the relation between neighbouring
  stretches under the travelling drive.

## Novelty

Within the repository: `knowledge/gaps.md` (rank 1), `knowledge/Q2.2.md`
(open items 3 and 4) and `knowledge/Q3.2.md` (open item 2) record that no
function test had been made on a self-organised subsystem. This is the
first. The nearest noted works are Bartlett and Louapre 2022 (Gray-Scott
spots with a designed memory chemistry, survival under a toxin; eight runs,
no twin control) and Kolchinsky and Wolpert 2018 (the definition, one small
food-seeking example).

Outside the repository: I made no literature search; this iteration was run
without web access. The reviewer made a brief one (`review.md`, "Novelty")
and found no work that applies this intervention, or an equivalent scramble
with a sham, to a self-organised dissipative structure, and found that
pinning and rebound of pulses at jumps in a parameter are established as
dynamics. I have not read any of the works the reviewer lists. No claim of
novelty outside the repository is made here, and none should be until a
literature request has looked.

## What it does not show

- Standard: existence, one model, one parameter set, one dimension. The
  timescales that set the size of every effect were fixed by hand in I001.
- No value beyond reaction to the present. The drive effect is the value of
  a forecast by persistence. Under D1 and D3 a forecast by persistence is
  all the predictive information there is, and reacting to the present level
  obtains all of it. Nothing here shows a subsystem doing better by holding
  information about a future that its present surroundings do not already
  determine. The substrate result is, by the same theorem, a relation to the
  drive's present state held in the substrate. The comb did not isolate
  advance information.
- No test of memory. No arm separates the past of the substrate from its
  present.
- Not tested: a drive with hidden state, the only temporal drive under which
  memory beyond the present could have value; D2h, the slower travelling
  pattern of I001 where the horizon was longer; substrate substitution under
  D2; any dependence on noise level, feed contrast, switch interval, ring
  length or threshold; a zero with realistic scatter for the substitution
  and comb arms; other persistences of the Markov drive, so how the value
  grows with persistence between 0.5 and 0.9 is not known.
- The twin is nearly a copy of the run it shams for. Every twin-against-
  untouched comparison shows only that noise-sized differences do not
  matter.
- The masked substitution arms change the amount of substrate on the ring by
  a seventh to a quarter between donors.
- Intervals: histories are independent, forks within a history are averaged
  first. Eight primary contrasts were fixed in advance; the many secondary
  numbers quoted carry unadjusted 95% intervals and some will exclude zero by
  chance. Per-history drive effects under D1 vary widely with the drive
  realisations (result 1), so sets of eight to twelve histories can differ
  by several points.
- No statement about free energy, work or gain (D015, C8).

What M01 would need for a pulse's persistence to depend on information about
the future and not the present (from the review, which I accept): a future
that the present level at the pulse does not determine; a response that must
be begun before the change to be of use and that a pulse can begin on a cue
(here amplitude follows the local substrate within 11 time units, which is
reaction; division takes 70 to 100 against a lead of 18 to 40; pulses do not
move at the pattern's speed); and a cue that is not itself the supply (here
the only carrier of a precursor is substrate diffusing in, so every
announcement is also a delivery).

Things I am unsure about:

- Why the net sign of the whole-ring substrate effect differs between D1
  and D3.
- The mechanism of the stationary-boundary effect, and whether its two sides
  differ at stationarity.
- Whether a remainder of up to a fifth of the D1 effect lies in something
  finer than region densities.
- Whether the value at a switch instant under D1 is smaller than inside an
  interval. Twenty histories say about nine tenths, not distinguishable from
  equal.

## Suggested next question

1. A clean test of advance information: the reviewer's pattern that moves in
   jumps (`review.md`, "A clean test of advance information"). Regions with
   fixed boundaries; at every switch the whole pattern of levels is rotated
   by s regions. Every arm then has the same law of the feed in space,
   including stationary boundaries everywhere, the same law in time at every
   point and the same levels on the ring, and arms differ only in where a
   region's next level is to be found now: in a neighbour (s = +1 or -1) or
   75 length units away (s = +3, -3, +5). No field is substituted, so there
   are no seams or fragments, and the design has three zeros with realistic
   scatter. This replaces the reversed-direction comb proposed in the first
   version of this report: reversing the pattern exchanges the two seams and
   removes neither confound.
2. For the substrate: a second twin as donor (a zero with realistic
   scatter); substrate taken from regions of the independent run at the same
   present level (the substrate-only analogue of the level-matched arm); and
   a donor that shares the present and differs in the past, which is the
   only test of the substrate as memory.
3. A temporal drive with hidden state (for example a second-order chain) is
   the smallest change that lets memory beyond the present have value for
   persistence. The method of this iteration applies unchanged: substitute
   fields from a history that agrees on the present state and differs on the
   hidden one.

## Changes after review

The review's seven required changes, and where each was made.

1. "Tracking, not prediction" is replaced, in short answer 2, the
   interpretation, result 2, candidate C1 and the second bullet of "What it
   does not show", by: predictive information with a value, of the weakest
   kind, a forecast by persistence, whose value exists only because the
   level persists. The switch-instant run under D1 was added to the record
   from the builder's driver under a rule committed first
   (`runs/posthoc_d1s.md`, `runs/configs_d1s.json`, `runs/out/D1s.npz`) and
   is reported as post hoc in result 1.
2. "All of the effect" is replaced by "at least about four fifths", with the
   remainder the level-matched arm could have missed (result 2).
3. The lineage-survival statements for the level-matched and shuffled arms
   are corrected: fragments (result 2, result 5, Deviations).
4. Substrate: the value-of-relationship claim is restricted to the
   whole-ring arm; the difference in substrate between donors is reported at
   each radius; the twin's coincidence with the run and its effect on the
   sham are stated; "record" is replaced by "the present substrate field"
   wherever no test of the past was made; the own-specific statement rests
   on the reviewer's donor with unrelated pulse positions, limit 0.3%
   (result 3, C2).
5. Comb: "negative in the narrower sense" and the first-100 argument are
   withdrawn; the ring-seam comparison and the D2 against D3 counts are
   added; the bundled negative value is stated as the result (result 4, C3).
6. Calibration: what the constant-drive case does and does not protect, the
   empty substitution calibration at r of 4 and 8, and the 126-history
   figure (Calibration).
7. Next questions: the reversed-direction comb is replaced by the reviewer's
   jump pattern.

`models/M01-rd-spots/SPEC.md` now says that the comb option also creates
stationary boundaries. The theory note has a section 7 with the corrections.

## Response to review

I accept every verdict of the review. One of its numbers does not reproduce
in size, and two differ slightly; evidence for all three is in
`analysis/out/after_review.md`.

- **The size of the effect at a switch instant under D1.** The review
  reports -13.2% [-19.7, -6.6] from 8 histories and reads it, against -20.1%
  inside an interval, as the effect scaling within D1 with how long the
  level in force will last. My rerun with 12 fresh histories gives -21.8%
  [-27.9, -15.8], as large as inside an interval. The two sets differ
  (Welch p = 0.015). Most of the gap is accounted for by the difference in
  pulse number between the two donors at the fork, which has zero
  expectation and correlates at 0.91 to 0.97 with the per-history effect:
  +4.1 pulses in the reviewer's set, -1.8 in mine. At equal donor numbers
  the effect is -18.5% [-22.4, -14.6] in the reviewer's set, -20.1%
  [-21.6, -18.6] in mine, -19.2% [-20.8, -17.7] in all 20, against -20.9%
  [-23.2, -18.5] inside an interval. This does not touch the verdict: the
  value at a switch instant is zero under D3 and clearly not zero under D1,
  so it exists only through the persistence of the level. What it changes
  is one sentence. The evidence that the size follows the persistence is the
  comparison between the two drives at each fork phase, and within D1 a fork
  at a switch instant costs about nine tenths of what a fork inside an
  interval costs, not two thirds.
- The review gives the shortfall of substrate left by the independent donor
  under D3 as 6 to 13%. From the stored first frames of all 12 histories it
  is 6.6% to 14.1% (largest at r = 4).
- The review gives the share of pulses in currently-high regions 20 time
  units after the fork as 0.848 for the level-matched arm against 0.855 for
  the twin. With shares computed per arm and then averaged I get 0.838
  against 0.848. Either way the gap at the fork (0.781 against 0.835) all
  but closes, which is the review's point.
