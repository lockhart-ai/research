---
id: I002
date: 2026-12-18
status: reviewed
---

# Review: function in M01

Written by a reviewer who did not build the work. Reviewed at commit 801da88
on branch `I002-function-in-m01`.

Every statement is marked by how it was checked: **[run]** I ran code and
looked at the output, **[read]** I read the source or record, **[not
checked]** I could not check it. My scripts are in `review/`, their printed
outputs in `review/outputs/`, the per-arm outputs of my own runs in
`review/out/`. Compute: about 50 minutes on two cores, all in the committed
integrator. Rules for my own runs were written in `review/prestated.md`
and committed before each run (commits 3d36db0 and c55c7a7). Nothing of the
builder's was edited.

Terms. A *fork* is a saved state of a run; an *arm* is a continuation from a
fork with something substituted. The *twin* is a separate run under the same
drive realisation with another noise seed; the *independent* run is under
another realisation of the same drive law. The *value of a relationship*
(Kolchinsky and Wolpert 2018) is viability with the relationship intact minus
viability with each side keeping its own statistics and the relationship
destroyed; here it is estimated as twin arm minus independent arm, so a
negative "independent minus twin" is a positive value. Percentages are of the
pulse count of the comparison arm over the first 200 time units unless said
otherwise; brackets are 95% intervals over independent histories.

## Recommendation

**Accept the measurements; narrow three of the four readings.** The model
change is clean, the pre-registration preceded the production runs, every
stored number I regenerated came out bit for bit, and every number in the
report's tables follows from the committed outputs. What does not stand is
part of the wording built on those numbers.

| Item | Verdict | In one sentence |
| --- | --- | --- |
| Calibration under the constant drive | **Stands** (chance), with its weight narrowed | 96 fresh histories give -0.19% [-0.87, +0.49]; all 126 give +0.03% [-0.55, +0.61]. The two arms are exchangeable by construction, so this calibration can only catch a fault in the driver, and it says nothing about the record or comb arms. |
| 1. Relationship to the drive | Numbers **stand**. "All of it is tracking of the present level" **stands narrowed**. "Not prediction" **does not stand as worded** | The level-matched arm shows that matching pulse density to the present level region by region restores the count, to within about a fifth of the deficit. But the value exists only because the present level persists: at a switch instant it is zero under the unstructured drive and -13% [-20, -7] under the Markov drive (my run). By the programme's definition this is predictive information with a value, of the weakest kind: a forecast by persistence. |
| 2. Substrate record | Numbers **stand**; reading **stands narrowed**; "the part specific to a run's own pulses has no effect" **stands, on other evidence than the report's** | Only the whole-ring arm is a clean scramble. The masked arms change the amount of substrate on the ring by 6 to 23% between the two donors and make a step at the mask edge four to five times larger with the independent donor than with the sham. The twin's pulses sit where the run's own pulses sit, so twin minus untouched cannot test the own-specific part. A donor under the same drive with unrelated pulse positions (my run, rule stated first) gives +0.01% [-0.29, +0.31] against the twin, which does test it. Nothing tested is a record of the past. |
| 3. Advance information | "Inconclusive" **stands**. "Negative in the narrower sense" **does not stand** | In the untouched runs the two windows at the ring's own seam, which have had the comb's roles since time zero, hold 21 to 34% more pulses than interior windows. The comb measured the first tenth to quarter of that adjustment. An effect of advance information of the size anyone expected cannot be read from it in either direction. |

## Reproduction

**Order and provenance.** [read] `git log` and the reflog are linear with no
amended or rewritten commit: model change 00:41:13 (d834644), pipeline and
pilot configuration 01:18:02 (7c78aa9), `prereg.md`, theory note sections 1
to 5 and `runs/configs.json` 01:22:21 (95234f0), first production outputs
committed 01:37:37, report 02:14 to 02:15. File times in the working copy
agree: `prereg.md` was last written at 01:22:05, the campaign's cache folder
was created at 01:22:39, and the first history finished at 01:23:36 after 57
seconds. So the campaign started about 18 seconds after the pre-registration
commit. Commit times are set locally, so this is consistency and not proof.
[not checked] Whether the pre-registration was pushed before the runs;
whether the theory note's estimates preceded the pilot as it says (the pilot
ran from `/tmp` between a server restart at about 01:12 and 01:18, its
outputs are not kept, and the note and the pre-registration were committed
together four minutes later). The pilot configuration does differ from
production in ring length, feed levels, switch interval, region length and
seeds, as dead end X09 requires.

**Departures from the pre-registration.** [read]

| Departure | Disclosed in the report? |
| --- | --- |
| The constant-drive calibration failed the rule as written; the campaign was already running in one invocation and went on; 24 further histories were added (`configs_d0x.json`, written at 01:28, three minutes after the six were seen; number fixed before they ran) | Yes |
| `runs/run.py` changed after the pre-registration commit and 18 seconds before the campaign (per-history cache); committed three minutes into the campaign. The diff touches no simulated or measured quantity | Yes |
| `analysis/analyse.py`: one line added after the pre-registration (per-history values kept) | Yes |
| `analysis/summarise.py` and `fit_course.py` added afterwards; the bootstrap of the explained share is post hoc | Yes |
| A non-zero U minus D is not read as the pre-registration said it would be | Yes |
| Seeds in the pre-registration header start at 20000, 21000, ...; the seeds used start at 20001, 21001, ... (the driver adds 1). The report's header is right | No (trivial) |
| Lineage survival in the shuffled and level-matched arms counts fragments of pulses cut at the transplant seams as pulses present at the fork (see Measurement) | No |
| The record arms' donors differ in the amount of substrate they put on the ring (see Alternative explanations) | In one sentence, without numbers |

No measure, horizon, window, radius, fork time or decision rule was changed
after the pre-registration. The eight primary contrasts and the Bonferroni
level are computed as pre-registered.

**Rule 2.** [run] The committed `.npz` files are the driver's output as
written: the ten histories I regenerated are identical to them in every
array (below). The per-history cache `runs/out/parts/` is ignored by git and
`run_all.sh` deletes it first.

**The model change.** [read] The diff of `rd1d.c` between d9294bd and d834644
leaves the update loop untouched apart from the loop's starting step, the
selection between the two travelling sequences on the comb's cells, and the
handling of a restart inside an interval. No added option reads the fields.
[run] The binary built from the committed source is byte-identical to the
one in the working copy. A binary built from the pre-I002 source gives the
same checksum, frames, time series and drive log as the present one for D0,
D1, D3 and D2 when no new key is used. I001's stored checksum for its
production run D1_s1 (41718c49eb8ec199) is reproduced.
`models/M01-rd-spots/test_rd1d.py` and `lib/test_subsystems.py` pass.

[run] My own checks, written without the builder's test code, at the
production grid and parameters (`review/check_restart.py`,
`outputs/check_restart.out`, 52 of 52 pass), for each of the four drives:

- saving states does not change the saving run;
- a state written at a switch instant, at a step that is not a frame time
  and inside an interval, then restarted with deliberately wrong seeds on the
  command line, gives the same final checksum, the same later frames and the
  same time series as the uninterrupted run;
- substituting a state's own fields is the identity;
- with a random mask and a donor from a run with other seeds, the first frame
  after a substitution of u holds exactly the recipient's values on the kept
  cells and exactly the donor's on the masked cells, and v is untouched
  everywhere; the same with u and v exchanged;
- a restart with a changed physical parameter is refused.

**Simulations.** [run] Ten histories, chosen by me, were regenerated with the
builder's driver (`review/reproduce.py`, `outputs/reproduce.out`): D1
histories 3 and 9, D0 2 and 5, the extension D0x 7 and 19, D3 4 and 10, D2 1
and 7; 464 arms and 30 base runs. Every final-state checksum and every
stored array (pulse count, autocatalyst, consumption, mean substrate, counts
by level, lineage survival, per-window values, frame times) is identical to
the committed one. The other 56 histories were not rerun.

**Analysis.** [run] `analyse.py`, `summarise.py` and `fit_course.py` rerun on
the committed outputs give `results.json`, `tables.md`, `summary.md` and
`fit.md` byte-identical to the committed files. Separately, my own code
(`review/recheck.py`, which does not import the builder's analysis)
recomputes from the `.npz` files every contrast the report quotes for the
calibration, the drive arms, the level-matched and shuffled arms, the record
arms at every radius and the comb, with my own assignment of comb roles; all
agree with the report to the digits printed (`outputs/recheck.out`). [read]
The numbers in the report's text and tables that I compared with
`summary.md` and `fit.md` agree.

No number failed to reproduce.

## Built-in answers

[read] No rule of the model refers to prediction or rewards it. The restart
options set an initial condition or the drive's future realisation; masks
are computed by the observer from a saved state before a continuation
starts. Rule 7 is respected.

Two outcomes are nevertheless prescribed by the set-up, and the report says
so for the first only:

- The sign and existence of the drive effect under D1 follow from I001's
  densities (about 3.3 pulses in a region held high, 0.6 in one held low)
  and from deaths being faster than divisions. The theory note derived both
  in advance. The measurement adds the size and the time course.
- The twin is close to a copy of the run it shams for. [run] Under D1, 78%
  of a run's pulse cells (v > 0.1) are pulse cells in its twin, against 30%
  in the independent run and 27% of the ring above threshold; the median
  distance from a pulse to the nearest pulse of the twin is 0.4 length units,
  against 3.7 for the independent run; the substrate fields correlate at 0.85
  (independent: 0.07). Under D3: 64%, 0.6 length units, 0.66
  (`review/twin_overlap.py`). All runs start from the same 16 pulse
  positions and the noise is weak, so the drive's history fixes where pulses
  are. "Twin minus untouched is zero" is therefore close to "a run compared
  with itself", and the twin cannot serve as a sham for anything that depends
  on where pulses are.

## Tuning

Set by hand in this iteration [read]: fork times and phase, continuation
length, radii, threshold 0.1, the comb's window (equal to the region length,
which makes the comb's seams coincide with the pattern's boundaries at every
fork), the 10-unit zones, the time windows, the primary measure. What moves
when they move:

- **Fork phase under D1.** All four D1 forks are 50 time units into an
  interval. [run] At a switch instant (8 fresh histories, rule R2 of
  `prestated.md`, stated first) independent minus twin is -13.2%
  [-19.7, -6.6], against -20.1% inside an interval; lineage survival to 200
  falls by 0.221 [0.193, 0.248].
- **Persistence of the drive.** Inside an interval the effect is -20.1% at
  persistence 0.9 and -5.3% at 0.5 (the builder's numbers). At a switch
  instant it is -13.2% at 0.9 (mine) and +0.4% at 0.5 (the builder's). The
  effect scales with how long the level in force will last.
- **Everything else** (feed contrast, noise, ring length, switch interval,
  threshold): [not checked], and the report says so.

## Measurement

**The calibration failure.** [read] Under the constant drive the drive stream
is never read, the twin and the independent run are two runs from the same
initial condition with noise seeds s0 + 2 and s0 + 3, and both arms continue
under the noise stream of a third run. The noise generator is seeded through
a 64-bit mixing function, so adjacent seeds give unrelated streams. The two
arms are exchangeable and the expected difference is exactly zero. I looked
for an asymmetry in the driver (file paths of the two donors, the order of
arms, the mask, the scale used for percentages) and found none.

[run] Rule R1, stated before the run: 96 fresh histories, seeds 25001 to
25953, the builder's driver unchanged.

| Set | Independent minus twin, pulse count (0, 200] | Sign |
| --- | --- | --- |
| Builder's 6 (pre-registered) | +1.41% [+0.24, +2.59] | 6 of 6 positive |
| Builder's 24 (post hoc) | +0.59% [-0.82, +1.99] | 14 of 24 |
| Reviewer's 96 | -0.19% [-0.87, +0.49] | 46 positive, 50 negative; sign test p = 0.76 |
| All 126 | +0.03% [-0.55, +0.61] | 66 positive, 60 negative |

My 96 pass the pre-registered rule. Six histories drawn at random from the
120 others fail the rule in 4.1% of draws, which is the nominal rate. The
first six had a standard deviation of 0.78 pulses where the population has
2.36, so their interval was a third as wide as it should have been. **Chance
is the right reading**, and there is no bias: one of 0.6% would have been
excluded.

What this does to the other results. Nothing, in either direction:

- The scatter of this calibration (3.3% of the count per history) is the
  difference in frozen pulse number between two unrelated lattices. It does
  not enter the record contrasts, where both arms keep the same pulses and
  the same noise and differ only in the substrate put around them (scatter
  0.2 to 1.3% per history under D1), nor the comb contrasts.
- By the same token this calibration gives the record and comb contrasts no
  protection. The pre-registered zero for the record under the constant
  drive is empty at the two largest radii (2.7% of cells replaced at r = 4,
  none at r = 8) and is a lattice with no turnover at the others (lineage
  survival 1.000 in every arm). No zero with realistic scatter exists for
  the record arms or for the comb. For the record arms one is cheap: a
  second twin as donor, against the first.
- The calibration that carries weight for the drive arms is D3 at a switch
  instant (+0.4% [-4.3, +5.1]), as the report says. It resolves 4.7%.

**Intervals.** [run] Histories have distinct seeds for all three base runs and
are independent; forks within a history share base runs and are averaged
first, correctly. Bootstrap intervals over histories (20000 resamples) for
the headline contrasts:

| Contrast | Report (Student t) | Bootstrap |
| --- | --- | --- |
| D1 drive, independent minus twin | -20.1% [-26.2, -14.0] | [-25.1, -14.6] |
| D1 lineage survival to 200 | -0.230 [-0.286, -0.175] | [-0.281, -0.187] |
| D1 level-matched minus twin | +1.5% [-4.1, +7.1] | [-3.4, +6.1] |
| Share explained | 1.08 [0.85, 1.45] | 1.08 [0.86, 1.46] |
| D3 inside an interval | -5.3% [-9.1, -1.5] | [-8.4, -1.9] |
| D3 at a switch instant | +0.4% [-4.3, +5.1] | [-3.4, +4.5] |
| D1 record, whole ring | -1.47% [-2.27, -0.67] | [-2.14, -0.78] |
| D1 record, r = 2 | -1.00% [-1.32, -0.68] | [-1.28, -0.73] |
| D3 record, whole ring | +2.03% [+1.42, +2.64] | [+1.51, +2.54] |
| Comb, U minus D | -2.30% [-3.08, -1.51] | [-2.93, -1.59] |
| Comb, U minus S | +1.12% [+0.36, +1.87] | [+0.48, +1.76] |
| Comb, D minus S | +3.41% [+2.89, +3.94] | [+2.97, +3.86] |

The bootstrap is a little narrower, as expected with 12 units; no conclusion
changes. The Bonferroni treatment of the eight primary contrasts is as
pre-registered. The several hundred secondary intervals are unadjusted, and
the report says so.

**The explained share.** [run] The ratio is computed sensibly (numerator and
denominator resampled together; the denominator is eleven pulses away from
zero under D1) and its interval is honest. What it can exclude is modest:
level-matched minus twin is +0.9 pulses [-2.3, +4.1] against a deficit of
11.1, so a residual of up to 21% of the deficit (the report's own interval
says 15%) would not have been seen. The pre-registered tolerance was 3% of
the count; the interval is +-5.6%. "All of the effect" should read "at least
about four fifths".

**Fragments counted as pulses.** [run] Transplanting region by region cuts
pulses at the seams. At the fork the level-matched arm has 64.8 "pulses" and
the shuffled arm 65.9, against 57.8 for the twin and 58.7 for the
independent arm; ten time units later they have 60.0 and 61.9. About seven
fragments per ring vanish within 20 time units. Consequences: (i) the "share
of fork-time pulses in high regions" for the level-matched arm (0.781
against the twin's 0.835) is depressed by fragments; at t = 20 it is 0.848
against 0.855; (ii) the lineage survival of the level-matched arm (0.796
against 0.880), which the report presents as the one measure not restored,
is what the twin's survival becomes when a tenth of the "lineages" are
fragments (0.88 x 57.8 / 64.8 = 0.785). It is a counting artefact and not
evidence of anything left over. The pulse count over (0, 200] is inflated by
a fraction of a per cent at most from the same cause, which does not matter.

## Alternative explanations

### 1. The drive effect: what "tracking, not prediction" can mean

The level-matched arm is a fair test of one thing: whether the value lies in
anything finer than the match of pulse density to the present level of each
region. It does not, within the resolution above, and this holds although
the arm destroys every correlation of pulse positions with the twin's.

It cannot be a test of tracking against prediction, for two reasons.

- Under a Markov drive any information about the future is information
  about the present level (K01, K02). The arm restores the relation to the
  present level, so it restores all the predictive information there is. A
  "predictive component" that the arm could have failed to restore does not
  exist under D1, by theorem, whatever the data. The smallest such component
  the design could detect is therefore not a number: the design is blind to
  it by construction. The report says the exclusion is by theorem; its
  headline nevertheless reads as a measured finding ("measured, and exact in
  principle").
- The viability of a continuation depends only on the feed after the fork.
  Fields matched to the level in force are worth something only in so far as
  that level goes on. [run] The clean separation is a fork at a switch
  instant, where the twin's fields match the levels of the interval that has
  just ended: the value is zero when those levels say nothing about the next
  ones (D3, the builder's calibration) and 13% of the pulse count when each
  is kept with probability 0.9 (D1, rule R2). Inside an interval it is 5%
  when the level has 50 certain time units left and then even odds, and 20%
  when it has 50 and then 0.9. The value is the value of a forecast by
  persistence, and its size follows the persistence.

The programme defines predictive information as the mutual information
between a subsystem's present state and the future of its environment. By
that definition the arrangement of pulses under D1 holds predictive
information and this iteration has measured its value for persistence. What
is absent is any value beyond what immediate reaction to the present level
gives, which the programme distinguishes from anticipation (section 1,
"a fluctuating source can reward immediate reaction"). "Not prediction" in
the short answer, in candidate C1 and in "What it does not show" should be
replaced by that statement. Two further points the report already half
makes: the information is held by the population's density in each region
and not by any pulse (pulses in a matched low region survive as well as any
other), and nothing a pulse does acquires it; the population gets it by
differential death and division. The independent arm's loss is fast deaths
in regions that have too many pulses and slow regrowth where there are too
few.

### 2. The record

[run] `review/substrate_profile.py` regenerates the base states of four
production histories of D1 and D3 and compares the substrate of the run, of
its twin and of the independent run as a function of distance from the run's
own pulses (`outputs/substrate_profile.out`). Under D1:

| Distance from the run's pulses | Region now | u, own | u, twin | u, independent |
| --- | --- | --- | --- | --- |
| inside a pulse | high | 0.11 | 0.15 | 0.40 |
| 1 to 2 | high | 0.26 | 0.25 | 0.41 |
| 4 to 8 | high | 0.74 | 0.72 | 0.45 |
| beyond 16 | high | 0.98 | 0.91 | 0.35 |
| 4 to 8 | low | 0.45 | 0.46 | 0.45 |
| beyond 16 | low | 0.86 | 0.76 | 0.44 |

From this and from the stored mean substrate at the instant of substitution:

- **The masked arms do not keep the substrate's own statistics.** Whole-ring
  substitution leaves the mean substrate equal between the two donors
  (0.399 and 0.402 under D1). With a neighbourhood kept, the independent
  donor leaves 15 to 23% less substrate on the ring than the twin donor
  under D1 (0.33 to 0.30 against 0.39) and 6 to 13% less under D3. The
  reason is in the table: the cells far from a run's pulses are where its
  substrate is high, and an unrelated field is at the ring's average there.
  So at r of 0 and more, independent minus twin is the effect of removing a
  sixth to a quarter of the substrate from the places where it had
  accumulated, together with a richer near field at small r. Only r = -1 is
  the intervention the definition asks for.
- **The sham does not make the same kind of change.** The step in u created
  at the edge of the kept neighbourhood is 0.05 to 0.07 with the twin donor
  and 0.26 to 0.30 with the independent donor under D1 (0.10 to 0.13 and
  0.27 to 0.32 under D3). Because the twin's pulses coincide with the run's,
  the twin's substrate already has its dips in the right places. The
  mismatch between pulses and the substrate around them, and the step at the
  mask edge, are therefore present in one arm and nearly absent in the
  other, and the builder's design cannot separate them from "the
  relationship". My run R5 (last bullet) does in part: a donor with
  unrelated pulse positions and a step twice the twin's leaves the pulse
  count where the twin leaves it. The remaining half of the independent
  donor's step is the difference in level and density between unrelated
  regions, which is the relationship under test and not an artefact. The
  count effect also shrinks as the kept radius grows while the step stays
  the same size.
- **The builder's mechanism is supported.** Close to the run's pulses the
  independent substrate is richer by 0.12 to 0.26 at both feed levels;
  beyond 2 length units in high regions and beyond 8 in low ones it is
  poorer by 0.1 to 0.6. That is the report's "windfall near, loss far".
- **The sign reversal under D3 is real as a number.** Whole ring: 12 of 12
  histories positive under D3, 1 of 12 under D1; bootstrap intervals
  [+1.5, +2.5] and [-2.1, -0.8]. It was a secondary contrast; it survives
  any reasonable correction. The explanation (regions full under D1, not
  under D3) is untested, as the report says.
- **"Record" claims more than was tested.** What is replaced is the present
  substrate field, which follows the present feed level and the present
  pulses within 10 to 100 time units. No arm separates the past from the
  present: there is no substrate-only analogue of the level-matched arm
  (substrate taken from regions of the independent run at the same present
  level), and no donor that shares the present and differs in the past. The
  finding is that the present substrate's relation to the pulses and the
  drive is worth one to two per cent of the pulse count, with a sign that
  depends on the drive. Whether any of it is memory (P08) is open.
- **The own-specific part.** The report's evidence is twin minus untouched
  (within 0.2%). Because the twin's pulses coincide with the run's, that
  contrast compares a run's substrate with a near copy of it and shows only
  that the differences made by noise do not matter. [run] Rule R5, stated
  before the run and with the opposite expectation: for the 12 production
  histories of D1, a third run C under the same drive realisation, started
  from 13 pulses instead of 16 with another noise seed. Its pulses share 55%
  of the run's pulse cells (twin: 79%; independent run: 30%), and the step it makes at a mask edge is 0.12 to 0.15, twice
  the twin's and half the independent donor's. The twin-donor arms of this
  run repeat stored production arms and reproduce their pulse counts and
  autocatalyst exactly (192 arms). C-donor minus twin-donor, pulse count
  over (0, 200]: +0.01% [-0.29, +0.31] for the whole ring, -0.09%
  [-0.38, +0.21] at r = 0, -0.07% [-0.24, +0.11] at r = 2; lineage survival
  to 200 within 0.006. All three intervals include zero, so by the rule the
  report's sentence is supported and my expectation was wrong. The
  autocatalyst does respond for the whole ring (+2.3% in the first 50 time
  units, +0.5% [+0.2, +0.9] over 200): pulses take the undepleted substrate
  put next to them and their number does not change. Two consequences. The
  detection limit for the count is 0.3%, not 0.2%, and it rests on this
  contrast. And the independent arm's effect is not a mismatch of positions
  or an artefact of steps of this size: it comes from substrate that belongs
  to regions at another level and density, which is the report's reading.

### 3. The comb

[read] At every fork the pattern's blocks coincide with the comb's windows.
The block that enters a window during the first 100 time units sat in the
upstream window at the fork, and the substrate next to the seam had been
under it for up to 40 time units. So the first arrival is announced by the
substrate in both arms for the cells at the seam, and partly announced for
cells within a transport length of it. The report's sentence "in the first
100 time units, in which the first unannounced arrivals reach every point of
a window" is wrong; the first fully unannounced arrival comes after 100, and
only cells within one transport length (5 to 10 of 25 length units) ever
lose their precursor. The early window is where the two hypotheses differ
least.

[run] Rule R3, stated before I opened the per-window values. The travelling
pattern enters the ring at x = 0, so in every untouched run the first window
has an upstream neighbour unrelated to what will arrive and the last window
a downstream neighbour unrelated to what has left: the comb's roles U and D,
in place since time zero. From the untouched arms (12 histories, 8 forks,
time-averaged over 400):

| Pulses per window | Whole window | 10 units next to the seam | 10 units on the far side |
| --- | --- | --- | --- |
| Interior windows (2 to 29) | 0.97 | 0.41 (upstream), 0.36 (downstream) | |
| First window (role U since t = 0) | 1.21: +25% [+7, +42] | 0.64: +55% [+31, +80] | +5% [-21, +30] |
| Last window (role D since t = 0) | 1.28: +32% [+12, +52] | 0.57: +58% [+17, +99] | +13% [-9, +35] |
| First minus last | -8% [-33, +17] of interior | | |

For comparison the comb at 300 to 400 time units gives +1.9% (U) and +6.1%
(D) for the whole window, +4.4% and +15.8% next to the seam. The whole
pattern tells the same story: with identical statistics of the feed at every
point, the untouched D3 runs (a stationary boundary at every region edge)
hold 39.5 to 40.0 pulses and the D2 runs (no stationary boundary) 32.2,
which is 23% more.

Reading. A stationary boundary between two stretches whose levels are
independent raises the pulse number next to it by about half, on either
side, once the population has had time to adjust. The likely reason is that
a pulse near such a boundary draws on two independent supplies, so both are
low together a quarter of the time and not half. This is a property of the
present spatial structure of the supply and has nothing to do with advance
information. The comb's U and D effects are the first 400 time units of an
adjustment that ends four to twelve times higher. The difference between them, which
was the pre-registered contrast, is a difference in how fast the two sides
adjust; at stationarity the two sides are not distinguishable (-8%
[-33, +17]), though the interval is too wide to say they are equal.

Verdict on the test. The upstream scramble does two things at once: it
removes the precursor, and it creates a stationary boundary whose eventual
effect is +50% next to the seam. Any value of advance information that
anyone expected (the theory note: below 2%) is a small fraction of the
confound and has the opposite sign. So:

- the pre-registered reading (U minus D non-zero means advance information
  matters) is not supported, as the builder says;
- the builder's replacement (removing the precursor "did not lower
  persistence", "negative in the narrower sense") is not supported either:
  U minus S is the sum of a gain from the seam and whatever is lost with the
  precursor, and the first term is not known for the upstream side; the
  first-100 argument fails for the reason above;
- "inconclusive" is right, for a stronger reason than the report gives. A
  clean version is described below.

By the definition the report adopted, there is a definite result, and it
should be stated as one: the value of the relation between a stretch and its
neighbours under the travelling drive, taken as a whole, is negative, and
large (D2 against D3, -19% of the pulse number). Pulses do better when
neighbouring stretches of supply are unrelated. That statement bundles
advance information with present spatial coherence and cannot be divided
between them here.

## Novelty

Already implied by the ledgers [read]:

- That pulses are more numerous where the feed is high, die when the feed
  under them falls and are replaced slowly: I001's densities and the theory
  note's section 2, written before the runs. The existence and sign of the
  D1 effect restate them.
- That under a Markov drive nothing beyond the present can matter: K01 and
  K02. The zero at a D3 switch instant and the level-matched result confirm
  a theorem, as the report says.
- That D2 holds fewer pulses than D3 at equal local statistics: visible in
  the base counts of I001 and of this iteration, though neither report
  remarks on it. The comb's seam effect is that difference, one edge at a
  time.

New in this record, as far as I can tell: a measured value of the relation
between a self-organised structure's arrangement and its drive, with its
time course and its dependence on persistence; the demonstration that region
densities carry all of it; the size and sign of the substrate's
contribution; the seam effect.

Outside the repository. A brief search, not a literature request. Reading
levels: search-result titles, and a fetch tool's account of each page
opened; I read no full text myself.

- [Kolchinsky and Wolpert 2018](https://arxiv.org/pdf/1806.08053): the
  definition. Not reopened; the repository's note stands.
- [Bartlett et al. 2025, "The Physics of Life"](https://arxiv.org/html/2501.08683v1)
  (fetch tool's account of the arXiv page): reviews applications of semantic
  information; the worked cases it lists are a forager, Daisyworld and
  oscillator networks, and it names synthetic cells and active matter as
  platforms not yet used. It does not mention reaction-diffusion systems.
- [Sowinski et al. 2023](https://arxiv.org/pdf/2304.03286): the forager;
  agent supplied. Not reopened.
- [Bartlett and Louapre 2022](https://ar5iv.labs.arxiv.org/html/2210.05227)
  (fetch tool's account of the first half of the page): Gray-Scott spots
  with designed memory species under a toxin schedule; compared networks,
  not a scramble of the relation with statistics kept; no twin or sham in
  the part read. The repository's note (read in full in L002) agrees.
- [Rivoire and Bunin, arXiv:2512.01007](https://arxiv.org/abs/2512.01007v1)
  (abstract of v1 through the fetch tool): adaptation of a reaction-diffusion
  system to sequences of influxes, specific to the sequence. The
  repository's alert A1 records, from a full reading of v2, swap and
  permutation tests that match supply event for event. That is the nearest
  thing to a scrambling test on a self-organised state that I know of; it
  measures relative spatial takeover, not persistence of a bounded
  structure, and gives no value in the Kolchinsky-Wolpert sense.
- Pulse dynamics in heterogeneous media (search results only, not opened:
  [Nishiura and co-workers, Phys. Rev. E 75, 036220](https://link.aps.org/doi/10.1103/PhysRevE.75.036220)
  and related titles): pinning, rebound and annihilation of pulses at jumps
  in a parameter are established. The response of Gray-Scott pulses to a
  feed that changes under them is not new as dynamics.

I found no work that applies the Kolchinsky-Wolpert intervention, or an
equivalent scramble with a sham, to a self-organised dissipative structure.
A search of this depth cannot establish absence. The report makes no novelty
claim beyond the repository and should keep it that way until a literature
request has looked.

## Does the claim match the evidence

Standard claimed: existence, one model, one parameter set. Met for results 1
and 3 (as numbers) and for the whole-ring record contrast.

Headlines stronger than the evidence:

1. "All of that effect is tracking of the present feed level ... It is not
   prediction." See above: "at least about four fifths is the match of
   region densities to the present level; its value comes entirely from the
   persistence of that level; no value beyond reaction to the present is
   possible under these drives."
2. "The part of the record that is specific to a run's own pulses has no
   detectable value" and the second sentence of candidate C2. Not shown by
   twin minus untouched; shown by R5 for the pulse count with a limit of
   0.3%. Keep the sentence, change its evidence, and add that the
   autocatalyst does respond for a short time.
3. "Removing the relation by which a stretch's future feed is present
   upstream did not lower persistence." True of the net number, and not
   evidence about advance information.
4. "The substrate record matters a little" at radii of 0 and more: the arms
   differ in the amount of substrate by a sixth to a quarter. Report it.
5. Candidate C1's first sentence ("depends ... only through how well their
   present arrangement matches the present supply") is exact for viability
   from the fork on only if "present supply" means the present state of the
   drive, which under D1 includes the expectation of the next levels. As
   worded it invites the reading that the future plays no part; the
   switch-instant result shows the future is the whole of it.

### Bearing on the root

Function in M01, in the sense D015 allows, exists in the weakest form the
root admits: the arrangement of pulses holds information about the feed's
near future, because the feed persists, and their number depends on it, by
20% over 200 time units under the Markov drive. The information is held by
region densities, is acquired by differential death and division, and is
worth exactly what reaction to the present level is worth. Nothing here is
anticipation, and the two places where anticipation was possible gave no
usable answer (the travelling drive) or no test (the substrate as memory).

For a pulse's persistence to depend on information about the future and not
the present, M01 would need three things it lacks. First, a future that the
present level at the pulse does not determine: a drive with hidden state, or
a precursor elsewhere. Second, a response that must be begun before the
change to be of use and that the pulse can begin on a cue: here amplitude
follows the local substrate within 11 time units, which is reaction;
division takes 70 to 100 against a lead of 18 to 40, and pulses do not move
at the pattern's speed. Third, a cue that is not itself the supply: in M01
the only carrier of a precursor is substrate diffusing in, so every
announcement is also a delivery, and the stationary-boundary effect shows
that deliveries dominate. A slower pattern (lead longer than a division
time), pulses that drift up a substrate gradient fast enough to follow a
front, or a second diffusing species correlated with the feed's future and
not consumed as supply, are the smallest changes that would supply the
second and third.

## A clean test of advance information

The comb fails because it changes the present spatial structure of the
feed. A clean test must keep, in every arm and at every instant, the same
law of the feed in space (including where its boundaries are and whether
they move), the same law of the feed in time at every point, and the same
levels on the ring, and change only where the next level of a stretch is to
be found now. A pattern that moves in jumps does this.

**Drive (new option, declared in SPEC as an intervention on the
environment).** Regions of 25 length units with fixed boundaries, as in D1
and D3. A binary pattern g on the 32 regions. At every switch the whole
pattern is rotated by s regions: the level of region j in interval k is
g[(j - s k) mod 32]. Each region sees a fresh level every 100 time units,
as under D3; at every instant the ring holds the same levels in the same
cyclic order in every arm; all boundaries are stationary in every arm, so
the stationary-boundary effect is the same everywhere. The pattern is drawn
with 16 high regions and with equal numbers of unequal pairs at separations
1, 3 and 5, so that the number of regions that change level at a switch is
the same for every s used.

- s = +1: a region's next level is now in its neighbour on the low-x side.
- s = -1: the mirror image.
- s = +3, -3: the next level is 75 length units away, 7 to 17 transport
  lengths, where no pulse can feel it. s = +5 as a second far case.

**Histories and arms.** Twelve base histories under s = +3 and twelve under
s = +1, burn-in 2000. Forks at switch instants every 400. Every arm restarts
from the same state with the same fields and noise stream and differs only
in s from the fork on: +1, -1, +3, -3, +5. Continuation 800 (eight
switches). No field is substituted, so there are no seams or fragments.

**Measures.** Pulse count, autocatalyst and consumption per region, split
into the 10 length units at each edge and the middle 5, in 100-unit bins;
lineage survival to 200 and 400.

**Calibrations, all with realistic scatter.**

1. From s = +3 histories, arms +1 and -1 are mirror images in law, because
   under a rotation by 3 no region within two regions of another ever shares
   a level with it at any lag. Their difference must be zero.
2. Arms +3 and -3 from the same histories: zero for the same reason.
3. Arms +3 and +5: zero if 75 length units is far enough; if not, the far
   case is not far and the design must be widened before anything is read.
   Rule as in I002: fails if the 95% interval excludes zero and the estimate
   exceeds 1%.

**Contrasts (three primary, Bonferroni).**

- *Value of an announcing neighbour*: mean of arms +1 and -1 minus mean of
  arms +3 and -3, whole-ring pulse count over (100, 800], from s = +3
  histories. This is the Kolchinsky-Wolpert value of the relation between a
  region's next level and its neighbour's present level, with present
  spatial statistics, local temporal statistics and the levels on the ring
  identical.
- *Advance against retrospective*: within arms +1 and -1, the edge zone that
  faces the region now holding this region's next level, minus the edge zone
  that faces the region now holding this region's previous level, each
  taken as a difference from the same zones in the far arms. Both zones have
  the same present statistics; only the direction in time of the relation
  differs.
- *Acquired use*: from s = +1 histories, arm +1 minus arm -1. Fields that
  grew up with the announcement on one side, continued with it on that side
  or on the other.

**What would count.** Advance information has value for persistence in M01
if the second contrast excludes zero (Bonferroni) with the calibrations
passed. A null with its half-width is a result. From the comb's scatter the
design should resolve about 0.5% of the pulse count for the first contrast
and 1 to 2% for the zone contrasts.

**What it still cannot do.** A neighbour that announces a high level also
supplies substrate before the level arrives. In this design that is the same
in law at every instant in every arm, and only its correlation with what
follows differs, which is what information is. Whether to call a non-zero
result "use of advance information" or "a favourable ordering of supply in
time" is not decidable in a model where the cue is the supply. Say so in the
pre-registration. Pilot at other parameters (X09).

## Required changes

1. Reword short answer 2, candidate C1 and the first bullet of "What it does
   not show" as under "Does the claim match the evidence", and cite the
   switch-instant result (rerun it as part of the record if the assessor
   wants it in `runs/`; my outputs are in `review/out/D1s.npz`).
2. Replace "all of the effect" by the interval's meaning, and state what
   residual the level-matched arm could have missed.
3. Correct the lineage-survival statements for the level-matched and
   shuffled arms (fragments), or define the pulses present at the fork from
   the frame at t = 20.
4. Record: report the difference in substrate between donors at each
   radius; restrict the value-of-relationship claim to the whole-ring arm;
   say that the twin's pulses coincide with the run's and what that does to
   the sham; replace "record" by "the present substrate field" wherever no
   test of the past was made. Rest the own-specific statement on a donor
   with unrelated pulse positions (rule R5; outputs in `review/out/`), with
   its limit of 0.3%.
5. Comb: withdraw "negative in the narrower sense" and the first-100
   argument; add the ring-seam comparison and the D2 against D3 counts;
   state the bundled negative value as the result.
6. Calibration: say that the constant-drive case tests the driver and
   nothing else, that the record calibration is empty at r of 4 and 8, and
   add the 126-history figure if wanted.
7. Next-question list: replace the reversed-direction comb by the jump
   pattern above; a reversed pattern exchanges the two seams and removes
   neither confound.

## Objections and resolution

| Objection | Severity | Resolution |
| --- | --- | --- |
| Pre-registered calibration failed and was extended post hoc | Was potentially blocking | Resolved by 96 fresh histories under a rule stated first: chance. No bias |
| "Not prediction" contradicts the programme's definition; the value exists only through persistence of the level | Major (wording of the headline and of C1) | Reword; switch-instant result supplied |
| Level-matched arm cannot test for a predictive component, and resolves only a fifth of the deficit | Moderate | State both |
| Lineage survival in transplant arms counts cut fragments | Minor | Correct or redefine |
| Masked record arms change the amount of substrate by 6 to 23% between donors | Major for the masked contrasts | Report; restrict the clean claim to the whole ring |
| The twin coincides with the run, so the record sham lacks the mismatch and the edge step of the intervention, and twin minus untouched tests nothing about the own-specific record | Was major | Largely resolved by R5: a same-drive donor with unrelated positions gives +0.01% [-0.29, +0.31] against the twin. The report must change the evidence it cites and say what the twin is |
| "Record" implies memory; no arm tests the past | Moderate | Reword; add a level-matched substrate donor and a donor that differs only in the past in a later iteration |
| Comb: first arrivals are announced in both arms; the seam effect is ten times the comb's and unrelated to advance information | Major for result 4 | "Inconclusive" kept; narrower negative withdrawn; clean design supplied |
| No zero with realistic scatter for record or comb arms | Moderate | Add a second-twin donor; the jump design has three such zeros |
| Novelty outside the repository unchecked | Minor | Brief search found no prior application; a literature request should confirm before any claim |

## Not checked

The 56 histories not regenerated; any dependence on feed contrast, noise,
threshold, ring length or switch interval; the mechanism proposed for the
stationary-boundary effect; the explanation of the sign change of the
substrate effect between D1 and D3; the published texts of the works listed
under Novelty.

## Reviewer's files

| File under `review/` | What it does | Output |
| --- | --- | --- |
| `prestated.md` | Rules R1 to R5, each committed before its run | |
| `check_restart.py` | Restart and substitution checks, four drives | `outputs/check_restart.out` |
| `reproduce.py` | Regenerates chosen production histories and compares them with the committed arrays | `outputs/reproduce.out` |
| `recheck.py` | Recomputes the report's contrasts from the committed arrays, with bootstrap; ring-seam comparison (R3) | `outputs/recheck.out` |
| `configs_review.json`, `run_review.py`, `analyse_own.py` | 96 fresh constant-drive histories (R1); Markov forks at a switch instant (R2) | `out/D0r.npz`, `out/D1s.npz`, `outputs/analyse_own.out` |
| `substrate_profile.py`, `twin_overlap.py` | Substrate by distance from a run's pulses in the three base runs; step at the mask edge; how far the twin's pulses coincide with the run's | `outputs/substrate_profile.out`, `outputs/twin_overlap.out` |
| `run_own_record.py`, `analyse_own_record.py` | Donor under the same drive with unrelated pulse positions (R5) | `out/R5_h*.json`, `outputs/analyse_own_record.out` |

All runs use the binary built from the committed `rd1d.c` with
`gcc -O3 -march=native`. Scratch was under `/tmp`.
