---
id: I001
date: 2026-12-17
question: Q2.1
scope: physics-alone
standard: existence
models: [M01@5f5256d]
seeds: [D0: 1-2, D1: 1001-1008, D2: 2001-2008, D3: 3001-3008, D2h: 4001-4004, D1theta: 1001-1002, D1fine: 5001-5002]
status: run
verdict: pending
---

# Report: acquisition baseline

Every number below comes from `analysis/out/tables.md`, written by
`analysis/make_tables.py` from `analysis/out/mi.json`,
`analysis/out/records.json`, `analysis/out/mi_far.json` and the run tables in
`runs/out/`. `run_all.sh` regenerates all of it from `runs/configs.json`.
Table numbers (T1 to T9) refer to `tables.md`. Estimates are means over runs
with the standard error over runs in brackets. "Measured" and
"interpretation" are kept apart throughout.

## Short answer to the brief

1. Measured. Self-organised pulses hold most of the available information
   about the present feed at their position (89 to 92% of its entropy), a
   memory of past feed that fades over about three switch intervals, and
   exactly as much information about future feed as the drive's own
   statistics pass on from the present: none under the unstructured drive,
   0.24 bits one interval ahead under the Markov drive.
2. Measured. That is not more than passive medium holds. The substrate in the
   gaps between pulses holds the same share of the available information
   about present and future, and an equally deep memory. Substrate in a run
   with no autocatalyst at all holds almost nothing (at most 0.06 bits).
3. Measured. The depletion profile at a place with no pulse on it tells
   whether a pulse was there earlier (0.2 to 0.3 bits around one switch
   interval back, still detectable 640 time units back, which is 6 to 32
   substrate refill times), and tells much more about the substrate that will
   be there later than the present feed level does (0.47 to 0.77 bits against
   at most 0.005 bits at a lead of 160).

Interpretation. Acquisition in this system is generic to the consumed medium
and is not a property that distinguishes the persistent subsystems. In the
brief's terms this is the first of its two outcomes: the programme's first
real claim has to be function.

## Literature status (reported first, as the brief asks)

I found no published measurement of this baseline, that is of the memory and
predictive information that reaction-diffusion spots hold about a fluctuating
feed. The search was about a dozen queries and cannot exclude one. Closest
work found, each verified by search on 2026-12-17:

- J. E. Pearson, "Does a flux-defined Markov blanket screen self-replicating
  Gray-Scott spots?", arXiv:2610.27235 (2026). Mutual information between the
  interior of a spot and a ring outside it, at constant feed, with a
  nearest-neighbour estimator. No fluctuating feed and no information about
  the future. Its remark that a band of surrounding field screens the
  interior because coupling is short-ranged is close in spirit to result 2
  here.
- S. Bartlett and D. Louapre, "Provenance of Lyfe: chemical autonomous agents
  surviving through associative learning", arXiv:2210.05227 (2022).
  Gray-Scott spots with an added learning network; no information measures.
- W. Zhong, J. M. Gold, S. Marzen, J. L. England and N. Yunger Halpern,
  "Machine learning outperforms thermodynamics in measuring how well a
  many-body system learns a drive", Scientific Reports (2021),
  doi:10.1038/s41598-021-88311-7. A driven spin glass; what the state retains
  about drives already applied, measured by representation learning.
  Prediction of future drive is not measured.
- K. Ueltzhoeffer, "On the thermodynamics of prediction under dissipative
  adaptation", arXiv:2009.04006 (2020). Theory only; proposes simulations.
- S. E. Marzen and J. P. Crutchfield, "Prediction and dissipation in
  nonequilibrium molecular sensors", Bull. Math. Biol. 82, 25 (2020).
  Designed sensors driven by environments with memory.

The exact part of the finding below (prediction of a Markov drive is bounded
by memory of its present) is elementary information theory and is implicit in
Still et al. (2012). It is not new. What appears to be new is the measurement
on self-organised structures with the passive comparisons.

## Result

### What happened to each pre-registered expectation

| | Expectation | Outcome | Key numbers (bits) |
| --- | --- | --- | --- |
| E1 | Subsystems hold at least half the entropy of the present feed level | Met | I(sub; Y_0)/H(Y_0): D1 0.505 (0.012) of 0.567; D3 0.847 (0.002) of 0.936; D2 0.909 (0.007) of 0.991. Largest surrogate: 0.011, 0.012, 0.098 |
| E2 | Under D3 memory fades over a few intervals | Met | lag -1: 0.390 (0.002); -2: 0.134 (0.004); -3: 0.046 (0.003); -4: 0.017 (0.002). Ratio lag -1 to lag 0: 0.46. Largest surrogate at these lags 0.016 |
| E3a | Under D3 nothing holds information about the future | Met | sub at lead +1: 0.001 (0.003), largest surrogate 0.018. All five systems at floor at leads 1 to 4 (T2-D3), and at 6 and 8 (T8) |
| E3b | Under D1 predictive information lies within the bounds set by memory of the present | Met within the 0.03 tolerance | sub at leads 1 to 4: 0.241, 0.141, 0.088, 0.054; SDPI bound 0.323, 0.207, 0.132, 0.085; band at lead 1: 0.234 to 0.248. Patch sits 0.005 to 0.025 above the upper extreme, which is the size of its cross-realisation floor (T3) |
| E3c | No system exceeds what the present feed level holds about the future | Met | sub 0.241 against 0.264; gap 0.375 against 0.407; patch 0.443 against 0.459 at lead 1 (T2-D1) |
| E4a | Medium with no V holds at most 0.1 bits | Met | largest value 0.059 (0.003), D3 at lag 0; at floor at every lead >= 1 under D3 and D2 |
| E4b | Subsystems hold no larger share of the available information than passive medium between them | Met | D1: f_0 = 0.891 (sub), 0.901 (gap), 0.949 (patch); f_1 = 0.915, 0.923, 0.966 (T4) |
| E4c | Subsystems hold a deeper memory than passive medium | Not met | D3 at lag -2: sub 0.134 (0.004), patch 0.077 (0.002), but gap 0.158 (0.004). The apparent advantage over the patch came from where patches can exist |
| E5a | Under D2, information at fractional leads | Met | sub at leads 0.25, 0.5, 0.75: 0.676, 0.420, 0.218; cross floor mean 0.04 to 0.05 |
| E5b | Under D2 a small excess at lead 1, floor beyond | Partly met | excess over cross floor at lead 1: sub 0.033 (0.010), gap 0.068 (0.013), patch 0.116 (0.009). The patch is above the stated 0.1. All at floor at leads 1.5 to 4 |
| E5c | Under D2h a larger excess at lead 1, floor at lead 4 | Partly met | lead 1: sub 0.201 (0.019), gap 0.253 (0.002), patch 0.359 (0.009), all above floor and 3 to 6 times the D2 values. But patch and gap pass the rule at lead 4 with an excess of 0.02 (see below) |
| E5d | Past and future differ under D2 | Met | I(sub; Y_-1) - I(sub; Y_+1) = 0.757 - 0.077 = 0.68 |
| E5e | No-V medium at floor for the future under D2 | Met | at floor from lead 0.5 on |
| E6a | Record of past occupation at lags 80 and 160 | Met | D1 0.227, 0.215; D3 0.271, 0.178; D2 0.187, 0.204 (s.e. 0.002 to 0.007); largest surrogate 0.10, 0.03, 0.03 |
| E6b | Record outlasts the refill time; mostly gone by 640 | First part met, second mixed | lag 320: D1 0.187, D3 0.117, both above floor. Lag 640 over the largest value: D3 0.15; D1 0.50 raw, 0.22 as excess over the cross floor. Still above floor at 640 in all three drives |
| E6c | Profile tells later substrate | Met except monotonicity under D3 | lead 160: D0 0.772, D1 0.690, D3 0.468, D2 0.659; feed level alone at most 0.085 at any lead. Under D3 it dips at leads 20 and 40 (0.603, 0.555) and recovers at 80 (0.598) |
| E6d | Under D0 almost nothing departs | Met | entropy of the target at most 0.189 |
| E7 | Persistence | Met | D0: no extinction. Minimum count at any frame: D1 30, D3 25, D2 5 (no run died out). Median completed lifetime: D1 420, D3 210, D2 210 (T1) |
| E8 | Budget closes | Met | consumption over feed inflow between 0.9986 and 1.0004 in every run |
| E9 | Robust to threshold and grid | Met | sub at lags -1, 0, +1: D1 0.423, 0.505, 0.241; threshold 0.2: 0.426, 0.497, 0.244; fine grid: 0.447, 0.520, 0.250 (T7) |

### Measured results in more detail

Persistence (T1). Under constant feed the pulses settle into a static lattice
of about 72 and nothing further happens. Under every varying feed there is
steady turnover, with divisions and extinctions in balance (D1: 6718 and
6785 in eight runs). Completed lifetimes are short compared with the drive:
medians of 420 (D1) and 210 (D3, D2) time units, that is two to four switch
intervals. A subsystem consumes substrate at 0.15 to 0.17 where the feed is
low and 0.30 to 0.43 where it is high. Tracking produced no births from nothing
and 12 mergers in about 77000 tracks.

Memory and prediction (T2, T3). Under D3 the descriptors hold 0.847 bits
about the interval just ended, 0.390 about the one before and 0.134 about the
one before that. The same descriptors hold 0.001 (0.003) bits about the next
interval. Under D1 they hold 0.505 bits about the present and 0.241, 0.141,
0.088, 0.054 about the next four intervals, against 0.264, 0.151, 0.090,
0.055 held by the present feed level itself on the same rows. Predictive
information is 91% of what the present level holds, the same fraction as the
memory of the present (89%).

Single descriptors (T5). Mass carries most of it (0.453 of the 0.505 bits at
lag 0 under D1). Velocity and asymmetry carry little about the present, but
under D2 they carry 0.24 and 0.29 bits about the previous interval, more
than about the present.

Subsystems against passive medium (T2, T4). In raw bits the gap window and
the patch hold more than the subsystems under D1 (0.720 and 0.828 against
0.505 at lag 0), because the feed level is less predictable a priori at
their positions (entropy 0.799 and 0.873 against 0.567: subsystems sit mostly
in high-feed regions). As a share of what is available the three are within
0.06 of each other under D1, with the subsystems lowest; under D3 the order
is gap 0.880, sub 0.905, patch 0.957. The single bit "is a
subsystem here" holds 0.286 bits about the present feed and 0.176 about the
next interval under D1, 0.049 and 0 under D3, 0.008 and 0 under D2.

Travelling drive (T2-D2, T2-D2h, T9). The local past holds nothing about the
feed one whole interval ahead, yet patch and gap under D2, and all three
systems under D2h, hold information about it. The no-V medium holds none. The
excess falls steeply with lead: under D2h the values at leads 1, 1.5 and 2
are 0.201, 0.037, 0.011 (sub), 0.359, 0.084, 0.021 (patch), 0.253, 0.054,
0.027 (gap).

Record (T6). Among probes with no subsystem on them, the profile identifies
those vacated about one interval earlier with 0.19 to 0.27 bits, 57 to 64%
of the entropy of that question. The share falls with lag: D1 0.64, 0.44,
0.27, 0.13 at lags 80, 160, 320, 640; D3 0.57, 0.29, 0.15, 0.05; D2 0.57,
0.41, 0.30, 0.18. The profile also holds 0.31 to 0.36 bits about whether a
subsystem will be there 160 to 320 later.

### Two results that need a caution

The excess at long leads under D2h. By the pre-registered rule, gap is above
floor at leads 3 and 4 and patch at lead 4, each with an excess of about
0.02 bits. I added a control after seeing this (T8, not pre-registered): the
same analysis at leads of 6 and 8 intervals in both directions, where no
physical route exists. Under D3 and D2 nothing passes. Under D2h one cell of
twelve passes (gap at lag -6, excess 0.031 (0.008)) and the excesses scatter
between -0.007 and +0.031. With four runs the rule therefore resolves about
0.03 bits under D2h, and the 0.02 excess at leads 3 and 4 is not established.
The lead-1 and lead-1.5 results are far above this.

The cross-realisation floor for the record. For subsystem descriptors this
surrogate behaves as intended (near zero under D1 and D3, about 0.04 under D2
and D2h, where a run contains only a few hundred independent feed values; the
permutation floor misses that entirely). For the record it does not give a
clean null. Under D0 the two runs start from the same sixteen seeds and end
as nearly the same lattice, so one run's occupancy is informative about the
other's profile (0.34 to 0.40 bits). Under D1 the surrogate is 0.08 to 0.09
bits, which I read as pulses arranging themselves relative to the region
boundaries, which are at the same places in every run. So part of each
`whether` and `later` value reflects fixed spatial structure common to runs,
and the excess over the cross floor is the part specific to a run's history.
Both are in T6. This reading is interpretation; I did not test it.

## Ablation

| | Ablation | Predicted | Observed |
| --- | --- | --- | --- |
| A1 | Remove the drive's temporal structure (D3 for D1) | prediction to floor, memory stays | sub at lead 1: 0.241 (0.005) to 0.001 (0.003); memory at lag 0: 0.505 to 0.847 |
| A2 | Decouple system and drive (cross-realisation surrogate) | everything to floor | sub: 0.003 mean (D1), -0.001 (D3), 0.047 (D2), 0.050 (D2h); not a clean null for the record, see above |
| A3 | Remove the subsystems (no-V twin, same drive) | below 0.1 | lag 0: 0.035 (D1), 0.059 (D3), 0.056 (D2); floor at leads >= 1 under D3 and D2; under D1 0.019 at lead 1, as the bounds require of a system that holds 0.035 about the present |
| A4 | Slow the travelling pattern and shrink its regions (D2h for D2) | longer horizon in time | excess at lead 1 up by 3.1 (0.2) for patch, 3.7 (0.7) for gap, 6.1 (2.0) for sub; detectable to lead 1.5 instead of 1 |
| A5 | Past against future at equal distance under D2 | asymmetric | sub 0.757 at lag -1, 0.077 at lead +1 |
| A6 | Remove the observer | no change | final state bit-identical with frame output off (`test_rd1d.py`) |

## Deviations

From the brief:

- D3 is the switching process with p_stay = 0.5. Leads are in units of the
  switch interval. A third passive comparison (gap window) and the occupancy
  bit were added. All decided in the pre-registration.
- No two-dimensional check. No figures: the report uses tables only.
- The model, estimator and subsystem tests cover the points the brief lists.
  The estimator test found a real bug before any model data was analysed
  (`exploratory/README.md`).
- Citations I could not verify and so do not cite: Bartlett and Bullock
  (2016), "A precarious existence: thermal homeostasis of simple dissipative
  structures" (three searches found only the 2015 paper). For Virgo (2011) I
  verified the thesis and that it treats individuation with simulation
  models, not the specific chapter on spots. For Froese, Virgo and Ikegami
  (2014) I verified title, authors and journal, not volume and pages.

From the pre-registration:

- Two edits to analysis code after the pre-registration commit and before
  any production result was analysed: `analyse_mi.py` skips the constant
  drive, whose targets have zero entropy; `make_tables.py` and
  `theory/I001-prediction-as-relayed-memory.md` were written while the runs
  were in progress (commit 862d5a9). Neither changes a pre-registered
  estimate.
- Added after seeing results, and labelled as such: the far-lead control
  (T8, the `--leads` option) and the ratio table T9.
- The pre-registered definition of the record's lifetime (first lag at which
  `whether` is at floor) could not be used. At lags 10 to 40 the target has
  very low entropy and, under D1, sits below the cross-realisation floor
  discussed above, so the definition returns the shortest lags. I report the
  share of the target's entropy against lag instead. On that measure the
  record has not reached zero at the longest lag measured.
- E6b did not say whether "a quarter of its largest value" meant the raw
  estimate or the excess. Both are reported.

## Candidate principle

Stated without reference to this model. None of these is a principle: there
is one model.

C1. For an environment variable that is Markov in time, the information any
part of a driven system holds about the variable's future is the information
it holds about the variable's present, passed through the environment's own
transition statistics. It is bounded above by the contraction coefficient of
those statistics times the memory of the present. Memory of anything earlier
than the present adds nothing. A persistent subsystem can therefore exceed
passive matter in predictive information only by holding a sharper record of
the present, or where the environment's future depends on more than its
present. Standing: derived exactly (theory note, section 1); the measurement
agrees with it to within 0.03 bits. It is known information theory, and its
use here is as a null that later claims must beat.

C2. In a driven medium, information about the supply is written into the
medium only where something consumes it. Where consumers exist, the medium
between them holds as large a share of the available information about the
supply's past, present and future as the consumers' own state does. Standing:
measured here; derived only in its trivial half (unconsumed substrate relaxes
to the reservoir value whatever the feed rate, so it keeps no trace).

C3. When the future of the local environment is already present elsewhere
and is carried in at speed c, a part of the system holds information about
its local future beyond what its local past contains only out to a lead of
about l_s/c, where l_s is the distance over which the medium transmits the
influence of the supply. The horizon is set by transport in the medium and
the speed of the pattern. Standing: argued; partly tested, see below.

C4. The record that a consumer's past presence leaves in the medium lasts
much longer than the medium takes to refill, because it is carried by the
arrangement of the consumers that remain. Standing: the first half is
measured (detectable at 6 to 32 refill times), the second half is an
untested argument.

## Attempted derivation

Full text in `theory/I001-prediction-as-relayed-memory.md`, written before
the production results were seen.

Section 1 (C1) is complete. Causality makes future, present drive and system
state a Markov chain; the data-processing inequality, the strong
data-processing inequality for the binary symmetric channel and Mrs Gerber's
lemma then give an upper bound and a two-sided band. Measured values respect
all of them. The band at lead 1 for subsystems is 0.234 to 0.248 and the
estimate is 0.241 (0.005), so the data cannot say where in the band the
system sits: the band is narrower than the estimator's error.

Section 2 (C3) is partial. It predicts that the excess at whole leads decays
as exp(-2d/l_s) in the distance d to the nearest edge of the region that will
arrive, with l_s at most sqrt(Du/F) = 5.8.

- Decay with lead under D2h: predicted ratio of lead 2 to lead 1 about 0.03;
  observed 0.05, 0.06, 0.11 (sub, patch, gap), consistent with it within the
  0.03-bit resolution found in T8. The same form gives 0.18 for lead 1.5
  over lead 1 (computed after seeing the data); observed 0.18, 0.23, 0.21.
- D2 at lead 2 and beyond: predicted nothing; observed floor.
- Ratio of D2h to D2 at lead 1: predicted about 2.4 if the amplitude is the
  same; observed 3.1 (0.2), 3.7 (0.7), 6.1 (2.0). The prediction is too low.
- Amplitude: not derived. The weak-signal form cannot hold near an edge: the
  patch reaches 0.359 bits at lead 1 under D2h, a third of the maximum. A
  patch within half its own width of a boundary lies partly in the next
  region and feels that feed directly, so part of the effect is the system's
  own extent and not transport.

Section 3 (C4) is an argument only. The extraction does not store the
distance from a probe to its neighbouring subsystems, so the profile's
information could not be compared with that of the arrangement alone.

C2 has no derivation beyond the fixed point u = 1 of the unconsumed medium.
Why the gap between consumers should hold the same share as the consumers,
and not less, is not explained. A plausible route is that both are read-outs
of one quasi-static depletion field set by the feed and the positions of the
sinks, but I have not shown it.

## What it does not show

- Standard: existence only. The timescale relations that give memory its
  length (switch interval against refill time, decay time and division time)
  were set by hand, so the self-organisation standard is not met.
- Nothing here bears on function. Persistence and information were both
  recorded and no causal claim is made. One descriptive fact for the next
  iteration: D2 and D3 are statistically identical at a point and differ
  only in that D2's future is present upstream; under D2 there are fewer
  subsystems (29.9 against 39.5 per frame) and the same median lifetime
  (210). I do not interpret this: the two drives also differ in how low-feed
  zones cohere in space and time.
- Information is measured over the ensemble of subsystems that exist. Where
  subsystems are is itself informative about the feed (the occupancy bit),
  and the systems compared have different row sets. The comparison rests on
  the normalised shares f_0 and f_1.
- The estimator reads low near one bit in four dimensions (by 0.02 to 0.05
  at these sample sizes, `lib/test_mi.py`), so the lag-0 values under D3 and
  D2 are probably underestimates. Differences of a few hundredths between
  systems at lag 0 should not be read.
- One model, one parameter set, one dimension. D2h has four runs; the
  robustness runs have two.
- Thermodynamics. The reactions are irreversible and the feed is a
  relaxation to an ideal reservoir, so free energy and dissipation are not
  defined. Supply captured is the rate of substrate consumption. A consistent
  variant needs reversible reactions obeying local detailed balance, an
  explicit product with chemostats for substrate and product, and noise
  derived from the fluxes (SPEC.md). Still et al.'s relation between
  non-predictive information and dissipation cannot be tested in M01.

Set by hand: Du/Dv = 100, kappa = 0.09, F_lo = 0.01, F_hi = 0.05 (changed
once during exploration, from 0.02 and 0.04, to obtain turnover, before any
information was computed), region length 25 (10 in D2h), switch interval
100, p_stay = 0.9, both noise amplitudes and their form, the choice that the
feed modulates supply only, the grid, the initial seeding; and in the
observation: threshold 0.1, frame interval 10, the four descriptors, window
widths 3.2 and 0.8, clearance 0.4, probe spacing 16, record lags, k = 4, the
exclusion zone under D2, the tolerance and the decision rule.

Things I am unsure about:

- Whether the 0.02 excess at leads 3 and 4 under D2h is real.
- Whether the D1 cross-floor of the record is anchoring to region
  boundaries, as I read it.
- Stored outputs are 23 MB (`runs/out`, 34 sample tables). That is larger
  than "small". They are the basis of every number, and because the model is
  built with `-march=native` a rerun on another machine will not reproduce
  them bit for bit. They could be moved out of git.
- The seeding is identical in every run. For D0 this makes the two runs
  near-copies. For the varying drives the subsystem surrogates give no sign
  of a shared residue, but I did not test other initial conditions.

## Suggested next question

Q1.2 and step 3 of the order of inquiry: function. C1 and C2 say what a
function claim must beat: a subsystem that merely carries relayed memory, as
the medium around it does. Two designs follow from this iteration without
adding anything to the physics.

- Use the pair D2 and D3, which differ only in whether the future is present
  upstream, and ask whether capture or survival of a subsystem depends on its
  being within sensing distance of the incoming boundary, with the
  cross-realisation surrogate as the control.
- Before that, close C4: store the arrangement of neighbours at each probe
  and test whether the profile holds anything about past occupation beyond
  what the arrangement holds.

A second, independently built model is needed before C2 can be called a
principle. A thermodynamically consistent variant of M01 would allow the
non-predictive share of memory (at least 36% under D1 by C1) to be compared
with dissipation.

## References

Verified by search on 2026-12-17 unless noted.

- J. E. Pearson, "Complex patterns in a simple system", Science 261, 189
  (1993); arXiv:patt-sol/9304003.
- A. Doelman, T. J. Kaper and P. A. Zegeling, "Pattern formation in the
  one-dimensional Gray-Scott model", Nonlinearity 10, 523 (1997).
- N. D. Virgo, "Thermodynamics and the structure of living systems", DPhil
  thesis, University of Sussex (2011). Existence and topic verified; chapter
  not.
- T. Froese, N. Virgo and T. Ikegami, "Motility at the origin of life: its
  characterization and a model", Artificial Life (2014); arXiv:1311.2531.
- S. Bartlett and S. Bullock, "Emergence of competition between different
  dissipative structures for the same free energy source", in Advances in
  Artificial Life, ECAL 2015, MIT Press, pp. 415-422.
- S. Still, D. A. Sivak, A. J. Bell and G. E. Crooks, "Thermodynamics of
  prediction", Phys. Rev. Lett. 109, 120604 (2012).
- W. Zhong et al. (2021), J. E. Pearson (2026), S. Bartlett and D. Louapre
  (2022), K. Ueltzhoeffer (2020), S. E. Marzen and J. P. Crutchfield (2020):
  as given under Literature status.
- B. C. Ross, "Mutual information between discrete and continuous data
  sets", PLoS ONE 9, e87357 (2014).
- A. Kraskov, H. Stoegbauer and P. Grassberger, "Estimating mutual
  information", Phys. Rev. E 69, 066138 (2004).
- Y. Polyanskiy and Y. Wu, "Strong data-processing inequalities for channels
  and Bayesian networks", arXiv:1508.06025 (for the result of Ahlswede and
  Gacs, 1976).
- A. D. Wyner and J. Ziv, "A theorem on the entropy of certain binary
  sequences and applications (Part I)", IEEE Trans. Inform. Theory 19(6),
  769-772 (1973).
- A. Kolchinsky and D. H. Wolpert, "Semantic information, autonomous agency
  and non-equilibrium statistical physics", Interface Focus (2018);
  arXiv:1806.08053.
