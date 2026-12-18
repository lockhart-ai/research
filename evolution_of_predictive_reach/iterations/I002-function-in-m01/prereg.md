---
id: I002
date: 2026-12-18
question: Q2.2 (with Q3.2 item 2)
scope: physics-alone
standard: existence
models: [M01@d834644]
seeds: [D0: 20000-20053, D1: 21000-21113, D3: 23000-23113, D2: 22000-22113]
status: preregistered
verdict: pending
---

# Pre-registration: function in M01

Committed before any production run. Up to this commit the only runs made
were the model's tests and a pilot at parameters that differ from production
(`exploratory/README.md`, dead end X09). No run at the production parameters
has been made, with or without an intervention. The predictions are in
`theory/I002-value-of-a-relationship.md`, sections 1 to 5, committed with
this file; that note says which estimates preceded the pilot.

## System

M01 at commit d834644, parameters of I001's production runs
(`runs/configs.json`): ring of 800 length units, feed levels 0.01 and 0.05 on
regions of 25, switch interval 100, kappa = 0.09, noise 0.002 and 0.02. One
driving reaction, no energy budget: by D015, KL01, KL07 and alert C8 the
report will speak of persistence and substrate consumption only, and will
make no claim about free energy, work or gain. Memory, reproduction and
variation: none supplied.

The model's dynamics are not changed. The restart facility (SPEC.md) writes
the full state and restarts from it; a test shows that a plain restart
continues the uninterrupted run bit for bit. Every intervention sets the
initial condition of a forked copy or the drive's realisation from the fork
on. Rule 7: nothing in the facility looks at the fields or refers to
prediction; masks are computed by the observer before the continuation.

Drives: D0 constant; D1 Markov switching, persistence 0.9; D3 unstructured
switching (levels redrawn at each switch); D2 travelling pattern.

## Design

**Histories.** For each drive and each history index h there are three base
runs with their own seeds: A (drive realisation a, noise 1), its twin A'
(drive realisation a, noise 2, run separately from time zero) and an
independent history B (drive realisation b of the same law, noise 3).
Twelve histories for D1, D3 and D2, six for D0. States are saved at the fork
times after a burn-in of 2000.

**Arms.** Every arm is a restart from A's state at a fork, so every arm has
A's drive from then on and A's noise stream. Arms differ only in which fields
are substituted at the fork.

*Intervention 1, relationship to the drive.*

| Arm | Fields at the fork | Role |
| --- | --- | --- |
| untouched | A's own | reference only |
| twin | both fields from A' | sham: fields shaped by this drive, other noise |
| independent | both fields from B | fields shaped by an independent realisation |
| shuffled | both from B, regions randomly permuted | independent, with seams (D1 and D3 inside an interval) |
| level-matched | both from B, each region filled from a region of B whose feed is at the same level now | restores only the coarse relation "fields match the present level of their region" (same forks) |

Effect of interest: independent minus twin. Forks: D0 at 2000 and 2600; D1
at 2050, 2650, 3250, 3850 (inside an interval, so "the present level" is
unambiguous); D3 at 2000, 2600, 3200, 3800 (switch instants) and at 2350,
2950, 3550, 4150 (inside an interval); D2 at 2000, 2800, 3600, 4400.
Continuation 600 time units.

Calibrations. D0: the difference must be zero. D3 at a switch instant: the
difference must be zero, because every level is redrawn at once (theory note,
section 1); this one has realistic scatter. The method fails calibration if
the 95% interval of independent minus twin for the pulse count over (0, 200]
excludes zero and the estimate exceeds 1% of the count, in either case. If it
fails, no effect elsewhere is reported as a finding until the cause is found.

*Intervention 2, record substitution.* The autocatalyst is left alone. The
substrate is replaced on all cells farther than r from every cell where
v > 0.1 in A's state at the fork, with the substrate of the twin (sham) or of
the independent history. r = 0, 1, 2, 4, 8 length units, and a whole-ring
substitution with no neighbourhood kept (labelled r = -1). Effect of
interest: independent minus twin at each r. Reported beside it, as
description and not as the effect of interest: twin minus untouched. Forks:
D1 and D3 at the inside-interval forks, D0 at its forks. The radii were
chosen after the pilot showed that cells farther than 16 from any pulse are
0.3% of the ring.

*Intervention 3, advance information under D2.* From the fork on, the cells
of one comb class follow an independent travelling sequence of the same law
and speed; all other cells keep exactly the feed they would have had. Windows
are the 32 stretches of 25 length units; class = window index mod 4; four
arms, one per class. A window whose upstream neighbour is scrambled has role
U (the stretch upstream no longer holds what will arrive); downstream
neighbour scrambled, role D (the stretch downstream no longer holds what has
just left); the window two away scrambled, role S; itself scrambled, role X.
Over the four arms every window takes every role once, with its own feed
identical in roles U, D, S and in the untouched run. Windows 0 and 31 are
excluded: they touch the seam where the pattern enters the ring. Forks at
2000, 2400, ..., 4800; continuation 400.

Held equal between U and D: the local feed at every point of the window at
every time (the same realisation); the law of the feed in both neighbours;
the fields at the fork; the noise stream; the kind and size of the change (one
adjacent window scrambled). Not equal: which neighbour's realisation is
replaced, and therefore the realisation of the diffusive exchange across that
edge. Effect of interest: U minus D. U minus S and D minus S are reported as
the size of either seam alone. The known limit is stated in the theory note,
section 4: the precursor and the lateral supply are the same physical
quantity in M01, so no arm can remove one and keep the other.

## Observation

- Rule for a subsystem: a maximal run of cells with v > 0.1
  (`lib/subsystems.py`, as in I001). Environment: the feed, and the substrate
  outside the run.
- Viability measures, fixed here before any is seen under intervention at the
  production parameters, from frames every 10 time units
  (`analysis/extract.py`):
  1. number of live pulses;
  2. total autocatalyst (integral of v);
  3. substrate consumption rate (integral of u v^2), the SPEC's stand-in for
     supply captured;
  4. lineage survival: the share of the pulses present at the fork that have
     at least one descendant (through division or merger, as linked by the
     tracker) present at 100, 200, 400 and 600 after the fork.
  For D1 and D3, measures 1 and 4 are also split by whether the pulse's
  region has high or low feed just after the fork. For the comb arms the
  measures are taken per window (whole window, and its upstream and
  downstream 10 length units) and averaged in the time bins (0, 50],
  (50, 100], (100, 200], (200, 300], (300, 400].
- Time course: windows (0, 50], (50, 100], (100, 200], (200, 400],
  (400, 600] and the frame-by-frame mean with its interval.
- Primary measure: number of live pulses, mean over (0, 200] (for the comb:
  summed over eligible windows, mean over (0, 400]), as a percentage of the
  comparison arm.
- Estimator: differences of means. Unit of replication: the history. A
  history's forks are averaged first; intervals are Student t over histories
  (11 degrees of freedom; 5 for D0). No mutual information is estimated in
  this iteration, so alert C25 and X08 do not arise.
- Primary contrasts (8): D1 drive, independent minus twin; D1 record,
  independent minus twin at the six radii; D2 comb, U minus D. With eight
  intervals at 95%, one excluding zero by chance has probability about a
  third, so the Bonferroni half-width (level 1 - 0.05/8) is reported beside
  each. An effect is called present only if the Bonferroni interval excludes
  zero; "suggestive" if only the 95% interval does.
- Environment's side: the substrate is the record; intervention 2 acts on it
  directly.

## Prediction

Theory note, section 5. In brief: zero under D0 and under D3 at a switch
instant; D1 drive -13% (-8% to -18%) in pulse count over (0, 200], largest
near t = 90, mostly gone by 400 to 600, lineage survival to 200 lower by 0.15
to 0.35; level-matched within 3% of the twin; D3 inside an interval and D2
swap -3% to -10%; D1 record -1% to -5% at r up to 2, falling with r; comb U
minus D zero, below 2%. No arm better than untouched.

## Ablation

The interventions are the ablations. The sham for each is the twin (or, for
the comb, the mirror-image role).

## What would count against

- *Persistence does not depend on the relationship to the drive* if, under
  D1, the Bonferroni interval of independent minus twin includes zero for the
  pulse count over (0, 200] and for lineage survival to 200. The detection
  limit reported will be the half-width of the 95% interval. From the pilot's
  scatter (17% of the count per fork at half the ring length) the design
  should resolve about 4% of the pulse count.
- *Persistence does not depend on the record* if the same holds for
  independent minus twin at every radius. Expected resolution from the pilot:
  better than 1%.
- *Advance information has no value beyond the mirror-image relation* if the
  interval of U minus D includes zero. Expected resolution: 2 to 3%.
- Against the derivation: a drive effect outside -8% to -18%, or positive; a
  level-matched arm that leaves more than a quarter of the deficit; a record
  effect below 1% in magnitude at r up to 2 (the theory note says what that
  would mean); U minus D different from zero.
- A null with its detection limit is a result and will be reported as one.

## Separating tracking from prediction (design constraint 6)

Under D1 and D3 every drive effect is a relationship to the drive's present
state: that is exact (theory note, section 1; K01 and K02). It is tracking,
not prediction, and the report will say so whatever the size. Quantified two
ways: (i) the share of fork-time pulses in currently-high regions in each
arm, and the split of the count and of lineage survival by the present level
of the region; (ii) the level-matched arm, as 1 - (level-matched minus
twin)/(shuffled minus twin), the share of the deficit explained by fields
matching the present level of their region. Only intervention 3 can show
anything beyond tracking.

## Check on built-in answers

The drives, the feed levels and the timescale ratios were fixed in I001 for
reasons recorded there, before function was considered. Chosen by hand in
this iteration: fork times, continuation lengths, radii, the comb's window
length (the region length, so that a scrambled stretch two windows away is
25 length units from the window, four transport lengths), the 10-unit zones,
the threshold 0.1, the time windows, the primary measure. The D1 effect is
expected to be non-zero for a reason that has nothing to do with prediction
(pulses under low feed starve); that is why it is labelled tracking in
advance. The comb removes by construction a relation the experimenter put
into D2; a zero there says the pulses do not use it, a non-zero says they do.

## Budget

Two cores, about 35 minutes of simulation. Committed outputs: four `.npz`
files of measures, a few MB. `run_all.sh` regenerates everything.
