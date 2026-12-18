---
id: I001
date: 2026-12-17
question: Q2.1
scope: physics-alone
standard: existence
models: [M01@5f5256d]
seeds: [D0: 1-2, D1: 1001-1008, D2: 2001-2008, D3: 3001-3008, D2h: 4001-4004, D1theta: 1001-1002, D1fine: 5001-5002]
status: preregistered
verdict: pending
---

# Pre-registration: acquisition baseline

Commit this file before any run.

Status of what came before this file: only exploratory runs (seeds 901 to 906,
described in `exploratory/README.md`). They fixed the regime and the grid and
were used to debug the pipeline. They also showed rough values of several of
the quantities predicted below. Where an expectation is informed by that
pilot, it says so; such expectations are weaker tests than the others. No
production seed has been run. The production configuration is
`runs/configs.json` and `runs/conditions.json` as committed in 5f5256d.

## System

Model M01 (`models/M01-rd-spots/SPEC.md`): substrate u fed at rate
F(x, t)(1 - u), autocatalyst v made by u + 2v -> 3v and removed at rate kappa,
both diffusing on a ring of length 800, weak noise. Du = 1, Dv = 0.01,
kappa = 0.09, F in {0.01, 0.05} on regions of length 25, switch interval
t_s = 100. Drives: D0 constant (F = 0.03), D1 two-state Markov per region
(p_stay = 0.9), D3 redrawn independently at each switch (p_stay = 0.5), D2 a
frozen random pattern travelling at c = 0.25, which at a fixed point is
statistically identical to D3. Runs last 24000 with the first 2000 discarded.

No memory, reproduction or variation is supplied. Pulses of v form, divide and
die through the reaction-diffusion dynamics. No rule refers to prediction.

## Observation

- Rule for identifying a subsystem and its environment: a subsystem is a
  maximal connected run of cells with v > 0.1 in a frame. Frames are 10 apart.
  Subsystems in consecutive frames are linked by overlap (`lib/subsystems.py`):
  one-to-one overlap continues an identity; a division ends the parent and
  starts two new identities; a merger ends the parents; no overlap forward is
  an extinction. The environment is the feed F(x, t) and the substrate u
  outside subsystems.
- Descriptors of a subsystem (fixed set of four): mass (integral of v), width
  (v-weighted r.m.s. half-width), velocity (centroid displacement over the
  last frame interval), asymmetry (v-weighted skewness). A subsystem present
  for less than one frame interval has no velocity and is not sampled.
- Sample times: the frame at each multiple of t_s, which is the last frame
  before a switch under D1 and D3, from t = 2700 to t = 23300.
- Future to be predicted: the feed level (0 or 1) at the subsystem's present
  position x, at time t + l t_s. Lead l = 0 is the interval that has just
  ended (the present), l < 0 the past (memory), l > 0 the future (predictive
  information). Leads: integers -4 to 4 for D1 and D3; for D2 also -0.5, 0.1,
  0.25, 0.5, 0.75, 1.5. Under D2, rows with x < c 4 t_s + 25 or x > 775 are
  excluded, because the feed that will arrive there is not yet in the domain.
- Passive comparisons, each with four statistics of u over a window (mean,
  slope, curvature, rate of change of the mean):
  (a) `passive`: a twin run with the same drive and no v at all, sampled at
  the subsystems' positions and times, window width 3.2;
  (b) `patch`: in the same run, a window of width 3.2 (the typical extent of a
  subsystem) centred in a gap between neighbouring subsystems, kept clear of
  both by 0.4. Such a patch fits only in gaps of 4.0 or more, which are rare
  where subsystems are dense, so patch rows are a selected sample;
  (c) `gap`: a window of width 0.8 at the midpoint of every gap of at least
  1.6, which gives one row per subsystem, without that selection.
  Also `occ`: the single bit "a subsystem covers this fixed probe now".
- Bound: I(Y_0; Y_l), what the present level of the local feed holds about its
  level at lead l, computed on the same rows; for D1 also the exact value for
  the stationary chain, 0.531, 0.320, 0.198, 0.125 bits at l = 1 to 4.
- Time over which a gain must persist: not applicable; nothing is selected.
- Estimator and its test cases in `lib/`: `mi.mi_dc`, the nearest-neighbour
  estimator of Ross (2014) for a continuous vector and a discrete variable,
  k = 4, on rank-gaussianised descriptors; `mi.mi_dd` (plug-in with
  Miller-Madow correction) for two discrete variables. `lib/test_mi.py`
  checks them against exact values at n = 2000, 8000 and 30000: bias below
  0.03 bits for true values up to 0.5 bits in four dimensions; a low bias of
  0.02 to 0.09 bits near 0.9 bits in four dimensions. Estimates are made per
  run (about 4000 to 12000 rows) and averaged over runs.
- Surrogate floors, both at the same sample size as the estimate:
  permutation (three per run and lead; target permuted across rows), and
  cross-realisation (one per run and lead; target taken from the drive of the
  next run of the same condition at the same positions and times). The second
  keeps all autocorrelation of descriptors and drive and is the stricter.
- Decision rule: an estimate is "above floor" if (i) its mean over runs
  exceeds the largest single surrogate value of either kind over all runs,
  and (ii) the paired difference (estimate minus cross-realisation surrogate
  of the same run) has a mean larger than three standard errors. Otherwise it
  is "at floor". Two estimates "agree" if they differ by less than the larger
  of 0.03 bits and two standard errors.
- What is measured on the environment's side (records left by activity): 50
  fixed probes, spacing 16, window width 3.2. At each sample time, for probes
  not covered by a subsystem, the record R = (mean, slope, curvature) of u
  over the window, and:
  `whether(s)` = I(R; a subsystem covered the probe a time s earlier), s in
  {10, 20, 40, 80, 160, 320, 640};
  `when` = I(R; class of the time since the probe was last covered), classes
  bounded at 20, 50, 100, 200, 400, 1000;
  `later(s)` = I(R; window-mean u at the probe a time s later is above its
  median), same s; compared with what the present feed level alone gives;
  `later_occ(s)` = I(R; a subsystem covers the probe a time s later).
  Lifetime of the record: the smallest lag in the list at which `whether` is
  at floor.
- Persistence: for every track, birth and end times and kinds. Completed
  lifetimes exclude tracks present at the first or last frame. Number of
  subsystems at every frame. Mean consumption per subsystem (integral of
  u v^2 over it), as the measure of supply captured.

## Prediction

E1. Memory of the present. Under D1, D2 and D3 the subsystem descriptors hold
at least half of the entropy of the present feed level at their position:
I(sub; Y_0) >= 0.5 H(Y_0), above floor. (Pilot: about 0.88.)

E2. Memory depth. Under D3, where the drive has no memory of its own, the
subsystems' information about past feed decays with lag over a few switch
intervals: I(-1)/I(0) between 0.2 and 0.7, above floor at lag -2, below 0.05
bits at lag -4. (Pilot-informed.)

E3. Predictive information is memory passed through the drive's own
transition statistics, and nothing more.
(a) Under D3, every system (sub, patch, gap, passive, occ) is at floor at
every lead l >= 1.
(b) Under D1, for sub, patch and gap and l = 1 to 4:
I(X; Y_l) <= lambda^(2l) I(X; Y_0) with lambda = 2 p_stay - 1 = 0.8 (strong
data-processing inequality for the binary symmetric channel), and I(X; Y_l)
lies between the two extremes allowed by I(X; Y_0):
upper H(Y_l) - h(h^-1(H(Y_0) - I(X; Y_0)) * e_l) (Mrs Gerber's lemma) and
lower H(Y_l) - h(e_l) - (1 - h(e_l)) (H(Y_0) - I(X; Y_0)), where
e_l = (1 - lambda^l)/2, h is the binary entropy and a * b = a(1-b) + b(1-a).
These are theorems for exact mutual information, so (b) tests the
measurement, with a tolerance of 0.03 bits. The physical content is where in
the band the estimates lie, which is not predicted.
(c) No system exceeds the bound I(Y_0; Y_l) on its own rows by more than the
tolerance at any l >= 1 under D1 or D3.

E4. Subsystems against passive medium.
(a) The no-V medium holds at most 0.1 bits at any lead under any drive
(substrate relaxes to u = 1 whatever the feed, so the feed leaves almost no
trace where nothing consumes), and subsystems exceed it by at least 0.3 bits
at l = 0.
(b) Subsystems hold no more of the available predictive information than the
passive medium between them. With f_0 = I(X; Y_0)/H(Y_0) and
f_1 = I(X; Y_1)/I(Y_0; Y_1), both on the system's own rows, under D1:
f_0(sub) <= f_0(gap) + 0.05 and f_1(sub) <= f_1(gap) + 0.05, and the same
against patch. (Pilot-informed for patch; gap not seen for D1 before one smoke
run.)
(c) Subsystems hold a deeper memory than the passive medium between them:
under D3, I(sub; Y_-2) > I(patch; Y_-2) and > I(gap; Y_-2). (Pilot-informed
for patch; held with less confidence than (b).)

E5. Travelling drive: information about the local future that is not in the
local past.
(a) Under D2 at leads 0.25, 0.5 and 0.75, sub, patch and gap are above floor.
(b) At l >= 1 the local past holds nothing about the feed to come. Expected
for sub, patch and gap under D2: an excess over the cross-realisation floor
between 0 and 0.1 bits at l = 1, and floor at l >= 2 (the region that will
arrive is then at least 25 away, more than four substrate diffusion lengths
sqrt(Du/F) = 5.8). Whether l = 1 clears the decision rule is not predicted.
(c) Under D2h (regions of length 10, c = 0.1, same local statistics), at
least one of sub, patch, gap is above floor at l = 1, its excess over the
cross floor is larger than the corresponding excess under D2, and all are at
floor at l = 4 (distance 40).
(d) Asymmetry: under D2, I(sub; Y_-1) exceeds I(sub; Y_+1) by at least 0.3
bits.
(e) The no-V medium is at floor at every l >= 1 under D2.

E6. Record in the environment.
(a) `whether(s)` is above floor at s = 80 and s = 160 under D1, D2 and D3.
(b) The naive expectation is that the record lasts as long as the substrate
takes to refill, 1/F = 20 to 100. The pilot suggests it lasts longer. Stated
expectation: still above floor at s = 320 under D1 and D3; at s = 640 below
a quarter of its largest value.
(c) `later(s)` is at least 0.3 bits at s = 160 under every drive including
D0, decreases with s, and exceeds what the present feed level alone gives at
every s.
(d) Under D0 the entropy of the `whether` target is below 0.3 bits at every
lag (a static arrangement leaves no departures to record).

E7. Persistence, descriptive only. D0: no extinction after the first 2000.
D1 and D3: at least 10 subsystems at every frame of every run. D2: the
population persists in most runs; a run in which it dies out would not be a
surprise. Median completed lifetime: D1 300 to 600, D3 150 to 350, D2 150 to
350. No claim is made that information causes persistence.

E8. Budget. In every run the mean consumption of substrate equals the mean
feed inflow within 1%.

E9. Robustness of the observation. For D1, the subsystem estimates at
l = -1, 0, +1 with threshold 0.2 (D1theta, same runs as D1 seeds 1001-1002)
and on the fine grid (D1fine, dx = 0.1, dt = 0.05, T = 14000) are within 0.08
bits of the D1 values.

## Ablation

A1. Remove the drive's temporal structure, keep its marginal (D3 against
D1). Predictive information at l >= 1 should fall to floor for every system
while memory at l <= 0 remains. (E3a)

A2. Remove the coupling between a system and its drive, keep everything else
(cross-realisation surrogate). All information should fall to the floor. This
is the floor itself.

A3. Remove the subsystems (no-V twin, same drive). Information held by the
medium should fall below 0.1 bits. (E4a)

A4. Change the travelling pattern's speed and region size together, keeping
the statistics at a point (D2h against D2). The horizon of predictive
information in time should lengthen as the speed falls, as stated in E5c.

A5. Reverse the direction of time in the question under D2 (lead -l against
+l): the same distance downstream and upstream. (E5d)

A6. Observer removed: `models/M01-rd-spots/test_rd1d.py` checks that a run
with frame output switched off ends in a bit-identical state. Removing the
observer changes nothing.

## What would count against

- E1: I(sub; Y_0) below 0.5 H(Y_0) or at floor under any varying drive.
- E2: memory at floor already at lag -1, or still above 0.05 bits at lag -4.
- E3a: any system above floor at any l >= 1 under D3. That would mean either
  an error in the pipeline (a leak of the future into the fields or into the
  targets) or a flaw in the surrogates, and would void the other results
  until explained.
- E3b, E3c: an estimate outside the stated bounds by more than the
  tolerance. Same consequence.
- E4a: the no-V medium above 0.1 bits anywhere.
- E4b: f_0 or f_1 of subsystems exceeding that of gap or patch by more than
  0.05 under D1. That would be the interesting outcome of the brief:
  subsystems hold more than passive medium, and we would need to know why.
- E4c: sub not above patch and gap at lag -2 under D3.
- E5a: floor at fractional leads. E5b: an excess above 0.1 bits at l = 1, or
  above floor at l >= 2 under D2. E5c: D2h at floor at l = 1, or its excess
  not larger than under D2. E5d: no asymmetry.
- E6a: at floor at s = 80 or 160. E6b: at floor at s = 320 (then the naive
  refill time was right after all), or not decayed at s = 640. E6c, E6d as
  stated.
- E7: an extinction under D0; fewer than 10 subsystems at some frame under
  D1 or D3; lifetimes outside the ranges.
- E8: a mismatch above 1%.
- E9: a difference above 0.08 bits.

A failed expectation is reported in the same detail as a met one.

## Check on built-in answers

Would these rules have been chosen without any interest in prediction? The
model's rules, yes: it is a standard reaction-diffusion system with a
fluctuating supply. The drives, no: D1, D2 and D3 were built to differ in
whether and where information about the future feed exists. That is a choice
about the environment, made to pose the question; it does not act on
subsystems differently from any other fluctuating feed, and E3 says in
advance that the amount of predictive information found will be whatever the
drive's statistics pass on.

Set by hand, with the reason:

- Model: Du/Dv = 100, kappa = 0.09, F_lo = 0.01, F_hi = 0.05, region length
  25, t_s = 100, p_stay = 0.9, noise amplitudes, the choice that the feed
  modulates supply only. Reasons in SPEC.md. F_lo and F_hi were changed once
  during exploration (from 0.02 and 0.04) to obtain enough turnover to
  measure lifetimes and records; that choice was made before any mutual
  information was computed.
- Observation: threshold 0.1 (pulse peaks are 1 to 2; the edge of a pulse is
  sharp); frame interval 10; the four descriptors; window widths 3.2 and 0.8;
  clearance 0.4; probe spacing 16; record lags; k = 4; the exclusion zone
  under D2; the tolerance 0.03 bits; the decision rule.
- Timescale relations that give memory its length (t_s against 1/F, 1/kappa
  and the division time) were set by hand and are not justified
  independently of their consequences. So this iteration can claim existence
  only, not self-organisation in the sense of section 0.2 of the programme.

Deviations from the brief, decided before running: D3 is implemented as the
same switching process with p_stay = 0.5; a third passive comparison (`gap`)
and the occupancy bit (`occ`) are added because the patch of full size exists
only where subsystems are sparse; lead time is in units of the switch
interval; the two-dimensional check is not attempted.
