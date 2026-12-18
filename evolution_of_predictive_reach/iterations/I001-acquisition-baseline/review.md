---
id: I001
date: 2026-12-17
status: reviewed
---

# Review: acquisition baseline

Written by a reviewer who did not build the work. Reviewed at commit 0c9d525
on branch `I001-acquisition-baseline`.

Every statement below is marked by how it was checked: **[run]** I ran code
and looked at the output, **[read]** I read the source or record, **[not
checked]** I could not check it. My scripts are in `review/`, their outputs
(small text tables) in `review/out/`. Nothing of the builder's was edited.

## Recommendation

**Accept with narrowed claims.** The model, the pipeline and every stored
number reproduce exactly, the order of commits is as claimed, no rule refers
to prediction, and the "relayed memory" result is correct. Three things do
not stand as worded:

1. "Pulses hold no more than passive medium" is not a measured property of
   the system. It depends on the descriptors, the lag, the noise level and
   the sampling time, and at lag 0 both sides are at the ceiling, where the
   comparison has no resolution. The supported statement is weaker: with the
   four pre-registered instantaneous descriptors, pulses and the depleted
   substrate between them hold comparable amounts, with no consistent
   advantage either way.
2. "Acquisition is generic" is supported for one model at one parameter set
   (plus the three variations I added), at the existence standard. Part of
   it is true by construction of the model and of the gap descriptors.
3. The substrate record is real but its long-lag part is not specific to
   the substrate, and "6 to 32 refill times" overstates what is shown.

## Reproduction

**Order and provenance.** [read] `git log` and the reflog: brief 21:35,
model and `lib/` 21:52, pipeline and exploratory record 22:08 (5f5256d),
`prereg.md` 22:09:40 (ad97b8a), theory note 22:12:42, production runs
22:28:41, analysis 22:38:25, report 22:40:30. `prereg.md`,
`runs/configs.json`, `runs/conditions.json`, `analysis/extract.py`, `lib/`
and the model source have no change after ad97b8a. File times in the working
copy agree: the first production table was written at 22:10, the D2 and D2h
tables at 22:20 to 22:25 (after the theory note was committed, which
supports its claim that its section 2 predictions preceded those results),
`mi.json` at 22:33. Commit times are set locally, so this is consistency,
not proof; no pre-registration was pushed before the runs. [not checked]
Whether intermediate results were looked at between 22:10 and 22:12.

Changes after pre-registration [read]: `analyse_mi.py` skips the constant
drive (disclosed); the `--leads` option for the far-lead control (disclosed,
labelled post hoc); T8 and T9 (disclosed, labelled post hoc in the report
and in `tables.md`). One change is **not disclosed**: in 0bd53e0, after
results existed, `make_tables.py` changed when the ratio f_1 is declared
undefined (bound below 0.05 in any run, instead of 0.02 per run). It affects
only D3, D2 and D2h, where the ratio is meaningless anyway, and no reported
number. No pre-registered criterion was changed.

**Tests.** [run] `test_rd1d.py`, `test_subsystems.py` and `test_mi.py` all
pass. The binary rebuilt from `rd1d.c` is byte-identical to the one in the
working copy.

**Simulations.** [run] Ten of the 34 production runs were regenerated from
`runs/configs.json` with `runs/run.py`: D0_s1, D1_s1, D1_s2, D3_s1, D3_s2,
D2_s1, D2_s8, D2h_s1, D1theta_s1, D1fine_s1 (with passive twins where
configured). For all ten the final-state checksum and every array of the
sample table are identical to the stored ones (`review/compare_runs.py`).
The other 24 were not rerun.

**Analysis.** [run] `analyse_mi.py`, `analyse_records.py`, the far-lead
control and `make_tables.py` were rerun on all 34 stored tables. `mi.json`,
`records.json`, `mi_far.json`, `checks.json` and `tables.md` came out
identical to the stored files. [read] The numbers in the report's tables and
text that I compared against `tables.md` agree (E1 to E9, T3, T4, T8, T9).

No number failed to reproduce.

## Built-in answers

**The model's rules.** [read] Nothing in `rd1d.c` identifies a pulse, refers
to prediction or uses the future of the drive. The drive and the noise use
separate random streams; the feed at a step depends on the drive stream up
to that step; under D2 the sequence is drawn in advance but only its
in-domain part acts. [read, run] The frame at a multiple of t_s is written
before the next level is drawn, so targets cannot leak; D3 at lead +1 is at
floor for every system, which confirms it. [run] Frame output off gives a
bit-identical final state. Removing the observer changes nothing.

**Three places where the outcome is arranged in advance.** None is hidden,
but the report presents each as a finding.

1. *The gap and patch descriptors are an algebraic meter of the feed.* Where
   v = 0 the model's own equation is du/dt = Du u_xx + F(1 - u). The window
   statistics are the mean of u, its curvature c (u_xx = 2c) and du/dt, so
   F = (du/dt - 2 Du c)/(1 - mean) is a direct estimate of the feed. [run,
   `review/rev_feedmeter.py`] That single number names the feed level in
   95 to 99% of patch rows and 91 to 97% of gap rows, and holds 0.69 to
   0.94 bits. Mean, slope and curvature without du/dt do as well as all four
   statistics, because at the sample time the substrate is in quasi-static balance. So
   "the substrate between pulses holds 90 to 96% of the entropy of the
   present feed" restates the equation of motion for any depleted,
   reaction-free substrate. It is not something the system acquired.
2. *The no-V medium holds nothing because of the form of the feed term.* At
   u = 1 the term F(1 - u) vanishes, so unconsumed substrate is blind to F
   whatever F is. The report says this ("trivial half" of C2), but C2 is then
   stated without reference to the model. With an additive feed (F - k u) the
   passive medium would carry the feed in full. C2's first sentence is a
   property of this feed term.
3. *E4b could only come out one way.* By the data-processing bound, f_0 and
   f_1 cannot exceed 1. The pilot had already shown the patch near the
   ceiling. With gap at 0.90 and 0.92, pulses could fail E4b only by scoring
   above 0.95 and 0.97, which the estimator cannot deliver (see Measurement).
   And f_1 is tied to f_0 by the band of E3b, so it is not a second test.

**Pilot.** [read] The exploratory runs used the production parameters and
showed the values of E1, E2, E3a, E4a, E4b (patch), E5 (floors), E6b and E7
before pre-registration. The pre-registration says so in general and flags
some items; E3a, E4a, E6a and E7 are not individually flagged. Most "met"
entries are therefore replications of the pilot on new seeds. The
expectations that were real tests are E4c (failed), E5b and E5c (partly
met), E6b (mixed) and the theory note's ratios (one failed).

## Tuning

Set by hand, as listed in the report and SPEC [read]: Du/Dv, kappa, F_lo,
F_hi, region length, t_s, p_stay, both noise amplitudes, feed on supply
only, grid, seeding, threshold, frame interval, the four pulse descriptors,
the four window statistics, window widths, clearance, probe spacing, lags,
k, the D2 exclusion zone, tolerance, decision rule. Not in the list and
consequential: **the sampling time** (only the last frame before a switch,
100 time units after the previous one) and **the choice of du/dt and
curvature as window statistics**.

What I varied [run]:

| Variation | How | Result |
| --- | --- | --- |
| Threshold 0.03 and 0.5 (builder: 0.1, 0.2) | `rev_phase.py` on regenerated frames of D1_s1 and D3_s1 | 0.03: pulses unchanged or slightly higher. 0.5: pulses lower (D3 lag 0: 0.70 against 0.85 for gap). Headline direction survives. |
| Sampling time 10, 20, 50 after a switch (builder: 100) | same | D3 lag 0: gap 0.01 to 0.04 above pulses at every phase. D3 lag -2: pulses above gap early in the interval (0.34 against 0.28 at phase 10, 0.35 against 0.27 at phase 20), equal at 50, gap above at 100. Phase 100 reproduces the builder's values. |
| Noise x5 (sigma_u 0.01, sigma_v 0.1) | two new runs each of D1 and D3 through the builder's pipeline (`review/configs_var.json`) | D3 lag 0: pulses 0.74, narrow gap window 0.56, patch 0.85. **Pulses hold more than the pre-registered unselected passive comparison.** D1: pulses 0.68 of the entropy, gap 0.74, patch 0.84. |
| Feed contrast 0.02/0.04 (the values used before the change during exploration) | same | All at ceiling (0.89 to 0.96). D3 lag -1: pulses 0.22 against 0.15 for gap and patch. Turnover falls four- to eightfold. |
| Switch interval 30 (builder: 100) | same | Memory of the present still 0.89 to 0.98 for all; D3 lag -1: pulses 0.63, gap 0.78, patch 0.81. |
| Descriptors: track age, peak, capture added to pulses; neighbour spacing added to gap | `rev_matched.py`, stored tables | See Measurement. Age changes the answer. |

In every variation predictive information under D3 is at floor and under D1
f_1 equals f_0 to within 0.02: the relayed-memory result is robust, as a
theorem should be. The pulse-against-passive comparison changes sign with
noise level, lag, sampling time and window. Two seeds per variation; no
standard errors worth quoting.

## Measurement

**Estimator, null case.** [run] Sound. The builder's known-answer table
reproduces. Under D1 and D3 the cross-run floor is at most 0.006 for pulses
and gap and 0.02 for the patch.

**Estimator near the ceiling.** [run, `review/rev_estimator.py`] The
builder's tests use balanced classes and one informative coordinate. At the
sample sizes and class balances of T4 (P(Y=1) = 0.87, 0.76, 0.71), with a
true share of 0.90 or 0.95, the estimated share is unbiased when the
information is spread over the four coordinates and low by 0.04 to 0.09
when one coordinate carries it. The bias therefore depends on how each
system's information is laid out, and its size equals or exceeds both the
differences read in T4 (0.89, 0.90, 0.95) and the 0.05 margin of E4b. For
pulses, mass carries most of the information, the unfavourable layout. The
shares in T4 cannot be ranked. The report's caution ("differences of a few
hundredths at lag 0 should not be read") is right but does not go far
enough, since E4b is still scored as met on exactly such differences.

**Unlike row sets.** [run, `review/rev_matched.py`] I paired every gap row
with the pulse to its left in the same feed region, so both are scored on
identical rows and targets (4270 pairs per run under D3, 8080 under D1,
eight runs each).

| | pulse (4 descriptors) | gap window | pulse + track age | gap + spacing |
| --- | --- | --- | --- | --- |
| D3, lag 0 (H = 0.894) | 0.865 (0.005) | 0.871 (0.004) | 0.859 | 0.878 |
| D3, lag -1 | **0.416 (0.004)** | 0.319 (0.004) | 0.545 | 0.348 |
| D3, lag -2 | 0.202 (0.005) | 0.193 (0.006) | **0.432** | 0.211 |
| D3, lag -3 | 0.068 (0.005) | 0.065 (0.003) | **0.240** | 0.066 |
| D3, lag -4 | 0.027 (0.003) | 0.026 (0.002) | **0.108** | 0.030 |
| D1, lag 0 (H = 0.419) | 0.389 (0.013) | 0.391 (0.014) | 0.389 | 0.397 |
| D1, lag -2 | 0.309 (0.012) | 0.335 (0.011) | 0.347 | 0.338 |
| D1, lead +1 | 0.176 (0.008) | 0.177 (0.008) | 0.177 | 0.179 |

Cross-run floors are at most 0.007 (D3) and 0.023 (D1). On identical rows:
both are at 97% (D3) and 93% (D1) of the entropy at lag 0; under D3 the pulse holds 0.10 bits
more than the gap about the previous interval; at deeper lags they are
equal with the pre-registered descriptors. E4c ("not met: gap 0.158 above
pulses 0.134") was a row-set effect. With the age of the track, which is
already in the stored tables, the pulse record holds two to four times what
the gap window holds at lags -2 to -4. Age is the observer's bookkeeping,
not an instantaneous state of the pulse, so whether it counts is a question
for the programme; but it is a descriptor of a persistent individual, which
is what the comparison is supposed to be about. Peak and capture add
nothing.

**Estimator-independent cross-check.** [run, `review/rev_classifier.py`] A
nearest-neighbour classifier trained on seven runs and scored on the eighth
gives lower bounds that cannot be inflated by dependence between rows. D3
lag 0: error 0.5% (pulse) and 0.3% (gap) against 31% for the majority
class. D3 lag -1: 0.249 (pulse) against 0.179 (gap) bits. D1: within 0.04 of
each other at every lead. Same picture as the matched estimates.

**How passive is the gap?** [run, `review/rev_halo.py`] Under D1 two thirds
of gap rows are within 4 length units of a pulse centroid, less than one
substrate diffusion length (4.5 to 10). Under D3 and D2 the median is 10 to
11. Under D3 and D2 the share held at lag 0 is 0.93 to 1.00 at every
distance up to 15; beyond 15 it is 0.62 to 0.69 under all three drives. So the result is not only a halo effect, but most D1
"passive" rows are the depletion zone of the adjacent pulse.

**Travelling drive, floors.** [run, `review/rev_null.py`] I built a better
null: the target taken 10 to 29 regions away in the same run's sequence, 40
surrogates per run. It keeps descriptors, rows, block structure and the
drive itself. Its mean is 0.035 to 0.042 (D2) and 0.056 to 0.070 (D2h),
equal to the cross-run floor, with a spread of 0.015 to 0.017 for a single
run. This confirms the builder: permutation floors understate by 0.04 to
0.07 bits under the travelling drive, every raw D2 or D2h value carries
that bias, and excesses are the numbers to read. The lead-1 excesses stand
(D2: pulse 0.036, gap 0.069, patch 0.118; D2h: 0.19, 0.26, 0.35). The D2
pulse value exceeds only 95% of the pooled null. The D2h excesses at leads
3 and 4 (0.010 to 0.017) are 1.3 to 2.3 standard errors of a four-run null
mean: not established, as the builder says. The pre-registered rule's
second criterion (three standard errors over four runs) is not reliable;
the rank within the shift null should replace it.

**Record, floors.** [run, `review/rev_record.py`] The cross-run surrogate
for the record is not a null for a second reason the report does not give:
the surrogate target is the other run's occupancy at an unrelated moment,
with entropy near 1 bit, while the real target, conditioned on the probe
being free now, has entropy 0.35 to 0.88. A time-shift surrogate within the
run gives the same 0.08 bits under D1 as the cross-run one, which confirms
the builder's reading that the floor reflects fixed spatial structure
shared by runs. Conditional estimates are the right tool; see below.

**Autocorrelation.** [run] Rows in one region and interval share a target.
The cross-run and shift nulls keep this structure and bound its effect at
0.006 to 0.02 bits (D1, D3) and 0.04 to 0.07 (D2, D2h). The out-of-run
classifier agrees. Autocorrelation does not account for any headline
number.

## Alternative explanations

1. **The record of past occupation could be memory of the feed.** Pulses
   live where the feed was high and the substrate remembers the feed.
   [run, `review/rev_record.py`] The feed history at the probe alone (no
   substrate) gives 0.18, 0.16, 0.16, 0.04 bits about past occupation at
   lags 80 to 640 under D3 and 0.22, 0.26, 0.41, 0.40 under D1, where it
   **exceeds** the profile's 0.23, 0.22, 0.19, 0.11 at every lag from 160.
   [run, `review/rev_record2.py`] Conditioned on the last four feed levels,
   the profile still holds 0.22, 0.17, 0.14, 0.04 (D3) and 0.08, 0.11, 0.11,
   0.06 (D1). So a record beyond the drive's history exists, but under D1 it
   is about half of what the report quotes.
2. **The long-lag record could be the live pulses, not the substrate.**
   [run] Distances from the probe to the nearest live pulse on each side
   (no substrate) give 0.03, 0.05, 0.07, 0.05 bits under D3. The profile
   adds 0.25, 0.14, 0.06 to that at lags 80 to 320 and 0.001 (0.006) at 640.
   Under D1 at 640 the arrangement holds more than the profile (0.17 against
   0.11). So C4's untested second half is supported at the longest lag and
   contradicted below it: up to about 320 (three refill times at F_lo) the
   substrate carries something the positions of neighbours do not; at 640 it
   carries nothing they do not. The builder said this test needed data the
   extraction did not store. It does not; pulse and probe positions are in
   the tables.
3. **"Tells the substrate later" is persistence of a slow field.** Under D0,
   where nothing happens, the profile holds 0.77 bits about the substrate
   160 later. The comparison with the present feed level is not the
   relevant baseline. This says the depletion field is quasi-static, not
   that activity leaves a forecast of the remaining supply.
4. **Information at lead 1 under the travelling drive could be extent, not
   sensing.** [run, `review/rev_horizon.py`] Binning rows by distance d to
   the incoming edge: pulses hold 0.82 bits about the next region at d < 1,
   where a pulse of half-extent 1.6 already overlaps it, 0.21 at d = 3 to 4,
   and nothing beyond 8 (D2). The report says this of the patch; it applies to
   all three.
5. **Information carried by where pulses are.** The single bit "a pulse is
   here" holds 0.29 bits under D1. Rows exist only where pulses do, so the
   per-row estimates leave that out. The report says so.

## Does the claim match the evidence

**Standard and scope.** Existence, physics alone: correctly claimed. The
report is clear that self-organisation is not met.

**Short answer 1 and C1 (relayed memory).** Supported. [read] The derivation
is correct. The chain Y_{t+l} - Y_t - X_t needs: the level at the row's
position is first-order Markov; the drive is not affected by the system;
the system and the row selection depend on the drive's past only; regions
are independent. All four hold under D1 and D3 by construction. The strong
data-processing bound and Mrs Gerber's lemma hold for any input
distribution, so the skewed marginal on pulse rows does no harm; I checked
the lower bound from convexity. It is a theorem, so "measured" in the short
answer should read "verified": E3b and E3c test the measurement. "Memory of
anything earlier adds nothing" should say "adds nothing beyond what it
contributes to knowing the present". The assumptions fail, as the note
says, when the future depends on more than the local present (D2), and
they will fail for any environment variable the pulses alter (below).

**Short answer 2, E4b and C2 (no more than passive medium).** Not supported
as worded. Lag 0 is at the ceiling and partly definitional; the shares
cannot be ranked within the estimator's layout-dependent bias; on identical
rows pulses hold more at lag -1 under D3; with track age they hold much
more at lags -2 to -4; at five times the noise they hold more than the
narrow gap window at lag 0. E4b should be scored "not resolved", not "met".
What stands: no consistent advantage of pulses with the pre-registered
descriptors, and passive windows hold more of the remote information under
the travelling drive.

**"Acquisition is generic."** Narrower than stated. It rests on one model,
one dimension, one parameter set and two descriptor sets, at the existence
standard. Half of it (present feed readable from depleted substrate) follows
from the equation; the other half (nothing without consumers) from the form
of the feed. The conclusion for the programme survives on a different
footing: correlation with the drive, and with a Markov drive's future, is
cheap for any responsive matter, so it cannot be the claim. That is an
argument from C1 and the equation of motion, not a measured comparison.

**C3 (spatial horizon).** Qualitatively supported, and better than the
report's ratio tests show. [run] The excess decays roughly exponentially
with distance to the incoming edge. Under D2 it is gone by 8 to 10 length
units for pulses and gap and by 10 to 14 for the patch; under D2h, whose
regions end at 10, it is down to 0.05 to 0.14 bits at 8 to 10. Fitted l_s in the note's convention
is 5.5 to 9.0, above the note's "upper estimate" of 5.8 in five of six fits
and close to sqrt(Du/F_lo) = 10. Near the edge the signal is not weak and
the patch shows a plateau, so the exponential form holds only in the tail.
The failed prediction (ratio 2.4 against 3.1 to 6.1) follows from the
too-short l_s. "Set by transport in the medium" is not shown to exclude
relay through pulses, which the note lists as a possibility.

**Short answer 3 and C4 (record).** Existence supported. "Still detectable
640 back, which is 6 to 32 refill times" should go: at 640 the excess is
0.03 to 0.06 bits, the profile adds nothing to the positions of live
pulses, and under D1 the drive's history explains more. Supported wording:
a substrate-specific record of past occupation of 0.06 to 0.25 bits up to
about 320 time units.

**Persistence, budget, robustness (E7, E8, E9).** Supported as descriptive
statements. E8 is a steady-state identity.

## Novelty

The builder was not given the programme owner's manuscript ("Self-financing
predictive information", July 2026). I read its sections 2, 2.1 and 8. It
is reference material here.

1. *What I001 restates.* C1 and section 1 of the theory note use the same
   chain as Proposition 1 (S_t - X_t - X_{t+1}, hence q <= min{m, I(X_t;
   X_{t+1})}). "Deeper memory adds nothing" and "a non-Markov drive is the
   only route by which deeper memory can pay" are the past-side counterpart
   of Proposition 2 and its closing remark on hidden state. The
   "non-predictive share" is the manuscript's m - q. "Acquisition is
   generic" is anticipated by Proposition 3 with Remark 1, and section 8
   already says passive responses can have q > 0 without using it. The
   headline principle is therefore not new to the programme and should cite
   the manuscript. What I001 adds to the propositions: the bound sharpened
   from q <= m to q <= lambda^(2l) m for the binary symmetric chain; a
   two-sided band that pins q to within 0.01 to 0.02 bits given m; leads
   beyond one step; and the observation that the bounds survive selection
   of rows by the system's own past.
2. *What the manuscript does not cover.* A physical instance for Remark 1's
   open question (whether driven matter with no designed channel sits off
   the predictive null set: in M01 it sits near the ceiling, for pulses and
   depleted substrate alike); the comparison with passive medium, however
   qualified; memory depth beyond the present; the travelling drive, where
   the local variable is i.i.d. in time (Proposition 1 would give q = 0)
   yet q > 0 because the system is coupled to the upstream pattern that
   becomes the local future, with a measured horizon of about 10 length
   units; and the record in the substrate.
3. *The no-feedback assumption.* It holds for every quantity scored against
   the feed: the feed is exogenous by construction and has no common noise
   with the fields, so D1 and D3 are inside Assumption 1. D2 is outside it
   for the local variable, not through feedback but because the system's
   update shares a cause with X_{t+1}. It fails for everything scored
   against the substrate or occupancy (`later`, `later_occ`, the record):
   the pulses make that environment. The pre-registration defines the
   environment as "the feed and the substrate outside subsystems", so half
   of the declared environment is endogenous, and the propositions do not
   bound it. The function step will be about that half.

## Housekeeping

[run] The 23 MB is 34 `.npz` tables in `runs/out/`. They regenerate bit for
bit on this machine in about 25 minutes. Keep in git: configs, conditions,
`production.log`, the 58 `.meta.json` files (they hold the final-state
checksums), and `analysis/out/` (0.8 MB, regenerates in 15 minutes). Move
the `.npz` out of git to a release asset or large-file store with a
checksum list, or drop them and regenerate. If they are dropped, replace
`-march=native` by fixed flags (`-O2 -ffp-contract=off`) so another machine
gives the same bits; otherwise keep the archive, because the stored
checksums are then the only way to tell a faithful rerun from a divergent
one. Fields are correctly never stored.

## Objections and resolution

| # | Objection | Severity | Resolution |
| --- | --- | --- | --- |
| 1 | "Pulses hold no more than passive medium" (short answer 2, E4b "met", C2) is stated as measured. It reverses with noise x5 (D3 lag 0: 0.74 against 0.56), with identical rows (D3 lag -1: 0.42 against 0.32) and with track age (lags -2 to -4: two to four times the gap). At lag 0 both are at ceiling. | Blocking for the wording, not for the iteration | Reword to "comparable, no consistent advantage with the four pre-registered instantaneous descriptors at this noise level". Score E4b "not resolved" and E4c "equal on identical rows". To claim more: matched rows, descriptor sets of the same kind on both sides, conditions off the ceiling, and a decision on whether track age counts. |
| 2 | Gap and patch statistics reconstruct the present feed algebraically from the model's equation (95 to 99% of patch rows). The lag-0 passive result is built in. | Major | Say so. Drop du/dt and curvature, or treat lag 0 as a calibration and compare only memory and remote information. |
| 3 | C2's first sentence (no trace without consumers) is a property of the feed term F(1 - u), stated as model-free. | Major | Restrict C2 to M01, or test an additive feed in the second model. |
| 4 | "Acquisition is generic" rests on one model, one parameter set, one dimension; the passive comparison behind it changes sign under variation. | Major | Word as "in M01, correlation with the drive is held by depleted substrate as well as by pulses". Base the programme conclusion on C1 and the manuscript's Proposition 3 and Remark 1. |
| 5 | Estimator bias near the ceiling is layout-dependent (0 to -0.09 in share) and not covered by `lib/test_mi.py`; the 0.05 margin of E4b is inside it. | Major | Add unbalanced near-ceiling cases with one-coordinate and spread layouts to the tests. Use out-of-run classifier bounds or matched rows for comparisons near the ceiling. |
| 6 | Record: the cross-run surrogate has the wrong target marginal; under D1 feed history alone tells more than the profile from lag 160; at 640 the profile adds nothing to live-pulse positions. "6 to 32 refill times" overstates. `later` is field persistence. | Major | Report conditional estimates (given feed history, given arrangement). Reword to a substrate-specific record up to about 320. C4 second half: supported at 640, contradicted below. |
| 7 | Most pre-registered expectations replicate a pilot run at production parameters; several are not flagged as such; E4b was not falsifiable in the interesting direction. | Major | State in the report which expectations were pilot-informed and count only the others as tests. Next time pilot at different parameters or pre-register before the pilot's information values are seen. |
| 8 | C1 restates Propositions 1 and 2 of the programme's own manuscript; the genericity conclusion is anticipated by Proposition 3, Remark 1 and section 8. | Major for framing, no fault of the builder | Cite the manuscript. Enter C1 in `log/principles.md` as a known bound with a sharpening, not as a new candidate. |
| 9 | Decision rule: three standard errors over four runs is unreliable; D2h leads 3 and 4 pass it without being real. | Minor | Use the within-run shift null (`review/rev_null.py`) and rank against it. |
| 10 | C3: l_s is 5.5 to 9.0 by direct fit, above the stated upper estimate; near-edge information is overlap, not sensing; relay through pulses not excluded. | Minor | Replace ratio tests by the distance-binned estimate. State the horizon as about 10 length units (8 to 14 by system). |
| 11 | Sampling only at the end of a switch interval; not listed among hand-set choices. | Minor | List it. Sample at several phases. |
| 12 | Undisclosed edit to `make_tables.py` (f_1 undefined rule) after results. No number affected. | Minor | Add to Deviations. |
| 13 | "Measured" for a theorem (short answer 1); "memory of anything earlier adds nothing" is loose. | Minor | "Verified"; qualify the sentence. |
| 14 | 23 MB of regenerable tables in git; `-march=native`. | Minor | As under Housekeeping. |

## What I checked and found sound

Commit order; absence of post hoc changes to pre-registered criteria;
labelling of T8 and T9; all model and estimator tests; bit-exact
reproduction of ten runs and of the whole analysis; no reference to
prediction in any rule; no leak of the future into fields or targets;
observer removal; the derivation in section 1 of the theory note; floors
under D1 and D3; the builder's two stated cautions (D2h leads 3 and 4,
cross-run floor for the record), both of which my nulls confirm; E3a, E5d
and the lead-1 results under the travelling drive.

## Not checked

The 24 runs not regenerated; reproducibility on another machine; the
literature claims and citations in the report; two dimensions; any
parameter variation beyond the six above; standard errors for my variations
(two seeds each); whether production results were viewed before the theory
note was committed.
