# Proposed ledger entries from the archive of 17 December 2026

**Verified by task A003: see `VERIFICATION.md` in this folder for the check of every entry below, including corrections to K15, K22, K25, K30, AP4, AP6, AX1 and AX6.**
**Ledger IDs: K14 to K18, K20 (host–parasite half), K21, K22, K26, K27 and K29 to K34 keep their numbers in `log/known-results.md`; K19, K20 (partner half), K23, K24 and K28 became candidates P15, P16, P17, P18 and P19, and K25 with AP4 became P12; AP1 to AP6 became P09 to P14; AX1 to AX9 became X10 to X18.**

Task A001. Written 17 December 2026 on branch `inventory/A001-archive-results`.

Nothing in this file is in a ledger. Each item is a proposal for whoever
holds the next assessment or synthesis. Finding numbers such as `M5.7` or
`A03.9` refer to `INVENTORY.md` in this folder, which gives the model, what
was set by hand, the numbers and the checks. Paths are relative to
`legacy/archive-2026-12-17/`.

**Base and numbering.** This branch was cut from `main` at commit 1b0f26c,
when the ledgers held K01 to K13, P01 to P06 and X01 to X07. While the
inventory was being written `main` moved on (to 37ae111): it now also holds
P07 and P08 (from I001), X08 and X09 (from I001's review), KL01 to KL06
(from the literature) and revised conditions on K04, K11 and K12. To avoid
collisions, proposed known results keep the numbers K14 to K34 (the K
series on `main` still ends at K13), and proposed candidate principles and
dead ends carry provisional labels AP1 to AP6 and AX1 to AX9, to be
renumbered by whoever adopts them. Section 4 was checked against the
entries on `main` as of 37ae111.

Strength of evidence uses the inventory's five words: derived; simulated;
independently audited; reviewed; exploratory and unreviewed. "Run here"
means the archive's own check script passed in a scratch copy for this
inventory. Where a statement is my inference from the files and not
something the archive says, it is marked **my reading**.

One fact applies to every proposal below and is not repeated each time:
**no archive model meets the self-organisation standard.** Every one
supplies its agents or its device. The priced ladder, relay and trace
models pay an income equal to an information score. The partner model's
success and reinvestment rules are written in terms of predictive bits. The
nested ladder and the host–parasite model assign returns by capacity and
compute no prediction at all. Only the A03 receiver, the A01a and A02
devices and the M7 constructions keep the observer's measure out of the
dynamics, and those are designed devices. The entries are known results
about hand-built systems. Their use to the current programme is as
baselines, controls, test cases and warnings.

## 1. Proposed known results

Numbered from K14. Each gives the statement, source, conditions, strength
of evidence and what it means for the current programme.

### On financing and reinvestment (leaf 1.4)

**K14. The reinvestment optimum of K10 exists only when reinvesting raises
future supply.** In the manuscript's machine, if the supply of return
packets is held at an external constant that matches the reference case,
net output is greatest at zero reinvestment (14.89 against 7.45 at one
half).
Source: `02_Models/01_Self_financing/reinvestment_review.pdf`, p. 1;
`reinvestment_checks.py`. Finding M1.2.
Conditions: the manuscript's 402-state network at return number 4, mean
power.
Evidence: independently audited (reconstruction without the author's
code); run here.
Meaning: an optimum of reinvestment is evidence of a supply that grows with
the predictor, not of prediction paying for itself. Any iteration that
finds an interior optimum should run the fixed-supply control.

**K15. Near its threshold the self-financing machine is mostly empty, and
its first predictive slot is paid for by the output reservoir.** At a
reinvestment fraction of 0.30 (threshold 0.25) the seeded deterministic
limit gives 33.33 predictive slots; the finite network averages 3.66 and
has none 85.45% of the time. From empty, the first slot arises through a
reverse copy that draws on the output reservoir with probability 0.999679,
after a mean wait of about 51,526 time units.
Source: same review, p. 2. Findings M1.3, M1.4.
Conditions: as K14.
Evidence: independently audited; run here.
Meaning: K09's threshold is a statement about a seeded mean-field limit.
"Persists" there does not mean "is present most of the time" in a finite
system. Bears on leaf 2.2 (establishment).

**K16. Keeping the surplus from a first forecast raises the chance of
establishing a better one, and equal work from any source does the same.**
In a designed receiver that tries one random edit, keeping the first twelve
packets' surplus raises the chance of sustaining a more informative setting
for 200 packets from 8.43% to 20.84%. Removing the earned surplus and
supplying the same amount from a donor restores 20.84% exactly. The effect
shrinks, among devices that try the better setting, to 0.14 points if the
trial may run 100 packets longer before the save decision, and to 0.25
points with a starting reserve of 24F in place of 18F.
Source: `03_Assignments/03_Financing/materials/assignment_03_memo.md`;
`assignment_03_review.pdf`, pp. 1–2. Findings A03.1 to A03.3, A03.12.
Conditions: one device, no heredity; hardware, spare inputs, random edit
rule, rollback rule and all prices supplied; the information score plays no
part in the dynamics.
Evidence: derived (exact propagation), simulated (400,000 histories),
independently audited (coordinator's separate calculation), reviewed; run
here.
Meaning: for leaf 1.4, what matters is the reserve held at the moment of
commitment. That the reserve was earned by predicting is irrelevant to
what it can buy. A claim that "prediction finances prediction" needs the
matched-transfer control.

**K17. A change can be affordable without being repaid, and information
can rise while surplus falls.** In the same receiver the second input's
extra expected return over 212 packets is 6.34F against 19.8F to install
it (payback about 662 packets). With 1 to 6 agreeing inputs the predictive
information is 0.189, 0.342, 0.467, 0.568, 0.650, 0.717 bits while mean
surplus per packet is 0.1000, 0.1299, 0.1287, 0.1113, 0.0843, 0.0508 F.
Source: same memo; review p. 8 (coordinator's check). Findings A03.7,
A03.8.
Conditions and evidence: as K16.
Meaning: the two halves of leaf 1.4 (replacement and expansion) come apart
in both directions. More predictive information is not more surplus once
each increment's cost is counted: a concrete saturation of the kind leaf 3
asks about.

**K18. Reserves that make an improvement affordable also make overwriting
a working capability affordable.** At the second edit, keeping the new
surplus raises the chance of a third useful input by 0.85 points and lowers
the chance of keeping the second by 4.89, for a net loss of 4.04 points in
holding any gain. If a new setting is saved only when its trial covered its
own running costs, the loss falls to 0.62 points.
Source: same memo; review p. 2. Findings A03.9, A03.10.
Conditions: as K16; the acceptance rule in the second half assumes a free
meter.
Evidence: derived, simulated (−4.114 ± 0.072 points), independently
audited, reviewed; run here.
Meaning: accumulation needs something that protects what is already held.
Bears on leaf 4.1 (reversal) and on what "sustained" must mean in the
definition of sustained accumulation.

### On arms races over a fixed supply (leaf 3.3)

**K19. In the partner-and-eavesdropper model the greatest sustained
capacity is set by an entry condition, and reinvestment is one of several
ways to reach it.** The next bit enters iff power per host exceeds the
current depth plus four; the ceiling is the largest n with
S > (n+3)(2n+3) and B > n+3 (12 at S = 620, B = 15.5; observed 11 to 12 in
16 of 16 runs). Disabling purchases leaves depth 1, but the writeup says
this is "by construction", since purchase is the only upward variation in
that variant. Funding purchases from all earnings gives the same result as
funding them from the prediction dividend. In the variants where hosts
vary at birth and nothing is purchased, depth 12 is sustained in 16 of 16
runs, and with the receiver's information removed in those variants, depth
0 in 8 of 8.
Source: `02_Models/05_Predictive_frontier/predictive_frontier.pdf`, pp. 4,
7; `all_cases.csv`; `assembly.cpp`. Findings M5.2, M5.4 to M5.8.
Conditions: agents, heritable configuration, success rule and unlimited
identical rungs supplied; fixed external flow; the reinvestment rule is
defined by the predictive measure.
Evidence: the entry rule is derived and checked (960 cases; run here). The
runs are simulated with an internal accounting audit. The last two
sentences are **my reading** of the summary table, confirmed by one-seed
reruns here. Not independently audited, not reviewed.
Meaning: the archive does not contain a clean test of whether removing
reinvestment stops accumulation with variation held fixed. It contains
evidence that it does not, in this model. The decisive test of leaf 6.4
(remove the advantage of forecasting, keep supply, costs and variation) is
met only by the birth-variation variants, and there the frontier does not
advance.

**K20. In both arms-race models capacity rises while the simplest types
persist, the mean falls, and the community captures less than a simpler one
would.** Host–parasite model: mean depth follows the square root of supply
(37.0 at the largest), hosts alone stay at 1.002, and external power into
hosts at A = 320 is 160.92 with parasites against 168.92 without.
Partner model: raising supply from 120 to 2,480 moves the sustained depth
from 5 to 12 and the mean from 2.67 to 1.05 bits; every class from zero
bits persists (proved for the matched system); with eavesdroppers removed
zero-bit cooperation earns 77.17 units of useful power against 53.34; and
existing pairs lose more components than they buy (470,610 against
402,336).
Source: `02_Models/04_Coevolution/coevolution_review.pdf`, pp. 1–4;
`02_Models/05_Predictive_frontier/predictive_frontier.pdf`, pp. 1, 5, 7, 8.
Findings M4.1, M4.4, M5.9 to M5.12.
Conditions: as K19; in the host–parasite model benefits are assigned by
depth and no predictor is run.
Evidence: derived and simulated; host–parasite equilibrium independently
audited (run here); partner model internally checked, unreviewed.
Meaning: extends P04. A rising frontier under loss avoidance comes with
falling access to the external supply. It is the shape leaf 4.1 describes
(frontier moves, most stay simple) without any expansion of access.

### On exploitation changing the value of prediction (leaf 3.2)

**K21. Using a forecast to extract work can raise the marginal value of
further information for a later user while lowering both users' returns,
and the sign depends on geometry.** Two optical calculations: the extra
return to a second bit rises by at least 0.00925 work units per pulse after
informed extraction; the extra return to two more bits rises by 4.61%. In
both, the better-informed receiver earns less than before and the gap
grows because the less-informed one loses more. The first effect vanishes
at an actuator limit of 0.5 and reverses at 2; the second reverses when
12.2% of the other output is accessible. A passive element reproduces the
second downstream effect with no predictor upstream.
Source: `03_Assignments/02_Optics/assignment_02a.md`, `assignment_02b.md`,
`assignment_02_review.pdf`; research log, "02r". Findings A02.1 to A02.6.
Conditions: designed devices, everything supplied, no costs, no change of
capability.
Evidence: derived with bounds, independently audited, reviewed; run here.
Meaning: "exploitation makes prediction more valuable" must be split, as
leaf 3.2 already does, into a change in predictability, a change in who
can predict, and a change in the value of prediction. Here only the third
occurs, by loss avoidance, and it is fragile.

**K22. In the relay model, residents' predictive information rises only
against a task their own activity has degraded.** As record lengths 1, 2
and 3 establish, the deepest resident's information about the next symbol
goes 0.0405, 0.1533, 0.3131 bits, while what the whole past offers goes
0.5310 (before consumers), 0.4663, 0.3688, 0.3247 and past–future
information goes 0.8920, 0.8763, 0.6727. If the signal is frozen at any
earlier stage, a community with fewer record lengths ends with more bits
and more gross power (0.5310 bits and 168.92 with no feedback; 0.3131 bits
and 59.56 with it). Total yield cannot exceed what one stored symbol gets
from the untouched signal.
Source: `03_Assignments/04_Ladder_audit/ladder_audit_04.pdf`, pp. 1, 4–6;
`materials/results.json`. Findings A04.3 to A04.8.
Conditions: priced relay at supply scale 320; income equals the
information score; each record length introduced by hand.
Evidence: independently audited (recomputed by other methods); run here.
Not reviewed.
Meaning: a rising score for the best subsystem is not sustained
accumulation unless it is scored on a common task. Leaf 0.1's "both sides
of the partition" is the right rule: here the environment's predictability
fell by more than the subsystems' share rose.

**K23. When the record of use decays by transport, it opens one further
step of memory and almost never a second.** With a residue that washes out
at a fixed rate and a carrier that avoids marked sides, a second stored
symbol persists in 21 of 100 retention settings at supply 320 and a third
in none; at supply 5,000 a second-then-third sequence occurs in 5 of 100,
and in 1 of the 400 settings scanned does the second type create the
third's advantage. In that case the third type reaches the same endpoint
without the second. Residents hold 0.001 to 0.02 bits, against 0.531 for
one stored symbol on the untouched signal.
Source: `03_Assignments/05_Environmental_traces/marks_and_memory_05.pdf`,
pp. 1, 3–5; `materials/sweep.csv`. Findings A05.2 to A05.5.
Conditions: income equals the information score; carrier's response and all
designs supplied; one sample per reader; counts are for the chosen mesh.
Evidence: derived and simulated, internally audited by a second exact
method; run here (including the full regeneration); scan counts recounted
here. Not reviewed.
Meaning: the best the archive has on leaf 3.1's hardest question. Replacing
an assigned sequence by a transport-derived record removed most of the
recurrence. A baseline expectation for any iteration on environmental
records: one step, then saturation.

**K24. The reason to store more comes from how the environment responds to
the record, not from the reader's access to it.** In the same model, a
second stored symbol grows at +0.0854 when offered; at +0.1820 if the
reader's own sample of the record is withheld at the same charge; at
−0.5000 if the marks are replaced by those of an independent history with
the same mass, ages, timing and cost; and at −0.4423 if the carrier
follows marks instead of avoiding them.
Source: same report, pp. 3–4; `materials/results.json`
(`reference.single`). Finding A05.6.
Conditions: as K23, supply 320, retention 0.5.
Evidence: as K23. The side-by-side arrangement is **my reading** of arms
the report describes separately.
Meaning: for proposal N001, the ecological consequence (a changed
opportunity) and the informational consequence (evidence left for a reader)
can be separated by intervention, and here they pull in opposite
directions for internal memory.

**K25. Whether an internal record or re-reading the environment wins is
set by the cost of a reading.** With up to eight samples of the record at
0.05 each, a reader storing one symbol and taking eight samples displaces
readers storing two or three, while holding less information (0.0128
against 0.0161 bits). At 0.50 per sample the winners store two (supply
320) or three (supply 5,000) symbols and take no samples. With exact access
to the record's balance and the last symbol, older symbols add nothing at
any retention rate.
Source: same report, p. 6; README of the kit. Findings A05.7 to A05.9.
Conditions: as K23; samples are independent draws; eight was the largest
count offered.
Evidence: as K23; the sufficiency statement is derived.
Meaning: leaf 1.3's remark that a record in the environment "moves the
holding cost off the subsystem" has a worked case with a crossover. A
measure of internal state alone would have scored the winning reader as a
loss.

### On what an extra bit predicts (leaves 4 and 4.2)

**K26. Under one shared law of motion a b-bit record of one observation
guarantees 2^b − 1 future catch times; with independent laws six bits
guarantee three.** For constant velocity the success of a b-bit record at
horizon t is min(1, 2^b/(t+1)), attained by one encoder at every horizon.
If position doubles each step the extent is b. If each horizon has its own
independent velocity, guaranteeing L times needs (L+1)! messages. In a
community with one unit of cost per bit, no record of any size can invade
in the independent world, while one bit gains +0.100 in the shared one.
The advantage disappears if the question is announced before the record
is written.
Source: `02_Models/07_Prediction_limits/prediction_limits.pdf`, pp. 3, 6;
`prediction_limits.py`. Findings M7.3, M7.7 to M7.9.
Conditions: perfect free sensor, known law, shared clock, fixed tolerance,
question after encoding; the community comparison uses a prescribed supply
at every horizon.
Evidence: derived; checked numerically by the author's script (run here).
Not audited, not reviewed.
Meaning: a derived instance of leaf 4.2's first bullet ("knowledge acquired
before its use is known") and of leaf 3.1's "shared regularities". It is
also the only archive case in which the grading of a sequence of
opportunities follows from the environment's law. The rewards on that
sequence are still put in by hand.

**K27. Whether an upgrade invades and whether it raises reach are different
tests.** Reach (extent L per bit B) rises iff ΔL/ΔB > L/B; invasion
compares extra work with extra cost. One independent bit that settles a
ninth site raises predictive information from one to two bits and lowers
reach from 8 to 4.5. Summed information over targets is bounded by
B + C(Y), with C the targets' total correlation.
Source: same note, p. 2. Findings M7.1, M7.2.
Conditions: targets, resolution, tolerance and free common equipment fixed
in advance.
Evidence: derived.
Meaning: supports keeping capacity, predictive information and extent as
three quantities (section 4), and proposal N002. A result that reports a
rising frontier in bits says nothing yet about reach.

**K28. How far a community climbs the reach ladder is decided by the
prescribed supply profile, and the first bit has its own entry
threshold.** With supply per horizon proportional to (t+1)^−α and total
100, the largest surviving record for α = 0, 1, 1.5, 2 is 8, 7, 6, 2 bits
(reach 31.9, 18.1, 10.5, 1.5). Raising total supply from 20 to 100 at
α = 1.5 moves it from 3 to 6 bits with the median at 2. The first bit
enters iff cue fidelity exceeds marginal cost over base cost (10/11 here),
whatever the supply; at fidelity 0.90 entry is blocked although records of
2 to 6 bits persist if introduced.
Source: same note, pp. 4–5. Findings M7.5, M7.6.
Conditions: heritable capacities, optimal encoders, linear cost, imposed
order of introduction, 255 fixed tasks.
Evidence: derived threshold; simulated equilibria with assertions (run
here). Not audited, not reviewed.
Meaning: a fixed, finite set of tasks: the note itself says "nothing here
proves indefinite expansion". A third independent instance of X02 (a
persistent state with no path to it).

### On a first record (leaves 2.1, 2.2)

**K29. A thermal two-state switch coupled to a telegraph drive holds
predictive information about the drive before it has any use.** With
coupling J, switch rate γ and drive flip rate r, the stationary correlation
is C = γ·tanh(J/kT)/(γ + 2r), the information about the drive a time τ
ahead is 1 − h2((1 − C·e^(−2rτ))/2) bits, and the drive supplies power
2rJC.
Source: same note, p. 8; script function `sensor_test`. Finding M7.10.
Conditions: rates obeying detailed balance for a fixed drive; external
drive with no feedback.
Evidence: derived; checked against the four-state generator for 21
parameter sets (run here).
Meaning: a physical instance of K03 with a closed form, consistent with
I001's finding that acquisition is generic. It is a ready test case with a
known answer for an estimator of predictive information (rule 3).

**K30. In a two-bath linear chain a record pays only if the slowest mode
is still correlated enough after the delay, and from nothing only a joint
change of sensing and acting can grow.** Net work per cycle is positive iff
the slowest mode's squared delayed autocorrelation exceeds T_cold/T_hot;
the best information per mode is ½·log2 of that ratio; a mode pays iff
2λτ < ln(T_hot/T_cold). Changing only the sensor or only the actuator from
zero loses work. Under an imposed gradient rule all 64 random starts lost
work first and then reached the single-mode optimum.
Source: same note, pp. 9–11. Findings M7.12 to M7.15.
Conditions: ideal quasistatic cycle with controlled access and selective
freezing; clock, barrier and construction costs excluded; work per cycle,
not power; the adaptation rule is imposed.
Evidence: derived and simulated by the author's script (run here). Not
audited, not reviewed.
Meaning: a derived threshold for leaf 1.2 and a concrete form of leaf 2.2's
"a sensor and an appropriate response may have little value in isolation".
The initial loss means a first paying record needs a reserve from
elsewhere.

### On bounds and on the nested ladder

**K31. Two bounds from information to work, with their conditions.**
(a) Correlation as fuel: with one bath, cyclic control, no interaction
energy at the endpoints and no other work source, mean work per extraction
is at most kT ln 2 · I(M; X). (b) A cue that points to fuel: reaching
expected payoff g needs I(X; M) ≥ R_X(g), the rate–distortion function for
that payoff, which is positive above the best uninformed payoff. Summing
(a) over many uses of one record counts the same resource repeatedly.
Source: `02_Models/06_Thesis/predictive_information_thesis.pdf`, p. 2;
`02_Models/07_Prediction_limits/prediction_limits.pdf`, p. 7. Findings
M6.1, M6.2.
Evidence: derived; both are standard results and should be cited to the
literature (the programme names Parrondo et al. 2015 and Shannon 1959),
not to the archive.
Meaning: the programme's leaf 1.2 states both. Recording them with their
conditions stops an iteration from crediting (a) where another work source
is present, or from adding (a) across targets.

**K32. On a fixed task the best return is concave in the information
budget, and three things this does not cover.** With fixed states, actions
and payoffs and free mixing of rules, the best expected return under a
mutual-information budget is concave; with convex cost, a net return that
has stopped rising cannot recover. This does not hold (i) for a particular
sequence of physical designs, which "can have jumps or increasing
returns"; (ii) under a hard limit on the number of record states, where a
mixture may need more states than either design; (iii) when capacity is
counted as window length: a record of one bit chosen from the whole history
can earn what a window of four symbols earns.
Source: `02_Models/06_Thesis/predictive_information_thesis.pdf`, pp. 3–4;
`harvest_checks.py`; `prediction_limits.pdf`, p. 7. Findings M6.4, M6.6,
M6.7.
Evidence: derived; the mixture result checked by linear programming (run
here).
Meaning: leaf 3.1 opens with this statement. Its three limits are the
answer to literature alert C3: threshold-shaped viability curves for single
design families do not contradict it.

**K33. A derived curve of greatest work against information for one
engine.** For a run-and-tumble particle in a movable trap with one noisy
reading, the greatest mean gross work per stroke is 0.2361·E0 times the
mean squared posterior of the direction, which with I bits is at most
[g⁻¹(I)]². No information gives zero work. The sign of the reading
(0.843 bits) gives 97.8% of what the full reading (0.913 bits) gives. A
delay before the first move erodes it: beyond 0.42 persistence times the
published target is out of reach of this sensor.
Source: `03_Assignments/01_Cues/assignment_01a.pdf`; research log, "01a".
Findings A01.1 to A01.6.
Conditions: gross trap work before sensing, reset and construction; one
reading; free endpoint; no thermal noise.
Evidence: derived, independently audited, reviewed; run here. That the two
bounds together give the whole curve is **my reading**.
Meaning: an answer to leaf 1.1's question ("can it be derived from the
source and the physical means of acting?") for one physical setting, with
the cost side (leaf 1.3) explicitly missing. A second derived curve
beside the one in literature alert A3.

**K34. Three further exact results for the nested ladder.** (a) Depletion
alone can reverse selection between two types while the newly reachable
source is untouched: an adjacent type's growth advantage is the new
source's supply minus the current mean return of the shared sources,
divided by copy energy times its size. (b) For K supplies drawn
independently from one continuous distribution above cost, the expected
number of coexisting types is the harmonic number H_K. (c) Total upkeep
equals replenished power, so a bounded supply and a least viable density
cap the largest sustained type whatever the access structure.
Source: `02_Models/02_Nested_ladder/ladder_of_gradients.pdf`, pp. 3–5.
Findings M2.3, M2.5, M2.8.
Conditions: nested access prescribed; no variation; nothing in the model
concerns prediction.
Evidence: derived; simulated check of (b); independently audited in A04;
run here.
Meaning: (a) is a derived instance of leaf 3.1's "depletion" bullet. (c)
is the nested-ladder form of K06.

## 2. Candidate principles

Labels AP1 to AP6 are provisional (see "Base and numbering"). "Implementations" counts independently constructed models in
the archive, not models under the current programme. None is derived in
`theory/`. None meets the self-organisation standard, so under rule 6 none
can be called a principle.

| ID | Statement | Source findings | Implementations | Derived | Open issue |
| --- | --- | --- | --- | --- | --- |
| AP1 | Where one predictor's activity raises the return to further prediction, it does so by lowering what simpler predictors can get. The better predictor's own return, and the community's capture, do not rise above what the undisturbed environment offered. | A02.2, A02.3, A02.6 (two optical calculations); A04.6, A04.8 (relay); A05.5 (trace); M4.4, M5.3, M5.11 (two arms races) | 6 models in 4 separately built families (optics; priced relay and trace; host–parasite; partners) | Partly (ceiling A04.8; M5.3) | Every case is loss avoidance over a fixed supply. Whether any physical setting gives the opposite sign is leaf 3.2's open question. This is a pattern across hand-built models from one workstream, not a result about physical systems. |
| AP2 | What a surplus can establish depends on the reserve held at the moment of commitment, not on how the surplus was earned. | A03.3, A03.12, A03.14 (matched donor; timing); M5.6 (funding from all earnings reaches the same frontier) | 2 | A03.14 is an exact expression | Both models supply the variation. Says nothing about where a reserve first comes from. |
| AP3 | Means that make a new capability affordable make the loss of a working one affordable too, unless acceptance is tied to the trial's own return. | A03.9, A03.10 | 1 | No | The acceptance rule was supplied and assumed free. The archive's review left open "what would let a system keep earlier gains". |
| AP4 | A subsystem holds a record internally only where an independent reading of the environmental record costs more than holding it. Cheap readings select for less internal memory and less held information. | A05.7, A05.8, A05.9 | 1 | Sufficiency of the record (A05.8) is derived | Readings were independent draws. Proposal N003 asks what happens when they are correlated. |
| AP5 | A record that serves many forecasts pays over separate records only when it must be made before its use is known and the forecasts share a regularity. | M7.7, M7.8, M7.9 | 1 | Yes, in that model | Perfect free sensor and known law. The note's own test: the advantage "should shrink if the task is revealed before the record is written". |
| AP6 | From no capability, a first paying step requires a matched change in two parts (sensing and acting, or signalling and receiving). Either part alone loses. | M7.15 (derived); M5.13 (deficits of 0.5 and 6.25 for one-sided changes) | 2 | Yes in M7c | In M5 the same mismatches impede descent equally, so this gives a barrier and not a direction. |

Also relevant to an existing entry: K16 to K18 and AP2, AP3 together say
that P05 (lifetime return exceeds renewal cost) is neither necessary nor
sufficient for a capability to be established and kept over a finite
window. See corrections.

## 3. Proposed dead ends

Labels AX1 to AX9 are provisional. Each was tried in the archive and failed there.

| ID | What was tried | Why it failed | Source |
| --- | --- | --- | --- |
| AX1 | Reading the rise of the best resident's score in the relay as accumulation of predictive information about the environment. | Scored on a common task, the environment's predictability falls at every stage and a frozen, simpler community holds more bits and more power. | A04.4 to A04.6; `03_Assignments/04_Ladder_audit/ladder_audit_04.pdf`, pp. 1, 5, 6 |
| AX2 | An assigned delay (each record length writes the lag one beyond itself) as the explanation of why a further forecast keeps becoming valuable. | The rule placed each opportunity by hand. Replaced by a record whose ages follow from transport, a second step occurred in 5 of 400 settings and was caused by the first in 1, where it was dispensable. | A04.3; A05.3, A05.4 |
| AX3 | Assuming that a useful environmental record selects for a longer internal record. | With cheap readings a reader with one stored symbol and eight samples displaced deeper memories while holding less information. | A05.7; `marks_and_memory_05.pdf`, p. 6 |
| AX4 | Inferring durable accumulation from changes becoming more affordable. | The same reserve that buys an improvement buys the overwriting of a working setting: a net loss of 4.04 points in holding any gain. | A03.9; `assignment_03_memo.md`, "the second intervention" |
| AX5 | Disabling purchases as the test of whether reinvested prediction earnings drive the climb. | In that variant purchase is the only upward variation, so the control removes variation too ("by construction"). With variation at birth the same ceiling is reached with no purchases. | M5.5, M5.7; `predictive_frontier.pdf`, p. 7; `all_cases.csv` |
| AX6 | Using front speed or population at an observer-chosen time as evidence that prediction is necessary for capturing work. | The review found no zero-information baseline, no bound over partially informed rivals, and no measurement of work; with unlimited time waiting equalises the total. | A01.8; research log, "01b" |
| AX7 | Inferring that an upstream device used a forecast from a downstream rise in the value of information. | A passive attenuator with a fixed phase delay produces the same downstream distribution. | A02.5; `assignment_02b.md`, "what survives a challenge" |
| AX8 | Counting capacity (window length, stored states, number of sensors) as predictive information. | One bit chosen from the whole history earns what a four-symbol window earns (M6.7); two sensors with identical noise are saved more often yet add zero information (A03.13); a shorter record with more samples wins while holding less (A05.7). | M6.7, A03.13, A05.7 |
| AX9 | Summing a record's information over many targets as if it were a work budget. | The sum counts reuse and can exceed the joint information by the targets' total correlation; summing the correlation bound over queries "would count the same resource repeatedly". | M7.2; `prediction_limits.pdf`, pp. 2, 7 |

## 4. Corrections to existing entries

Each names the entry, what the archive says, and the proposed change. None
is a contradiction of a derivation. Most narrow a condition or add a
source.

### Known results

- **K09** (threshold for persistence). Add to conditions: "seeded,
  deterministic limit. In the finite 402-state network at a reinvestment
  fraction of 0.30 the machine has no predictive slot 85.45% of the time
  (mean 3.66 against 33.33)." Source M1.3. Narrows.
- **K10** (best reinvestment). Add to conditions: "requires that the supply
  of return opportunities grow with the number of predictive slots. With
  the supply held at a matched external constant the optimum is zero
  reinvestment." Source M1.2. Narrows. Also: the finite optimum at return
  number 4 is 0.50409, and moving from 0.5 to it gains 0.014%.
- **K11** (a physical realisation exists; "all energy and current balances
  close"). The entry on `main` already says the result is at mean power
  with a fixed external work account per slot. Add: "an independent review
  reproduced the reference case and accepts the construction at mean
  power. It records two further open points: the first cycle after a slot
  is switched is not accounted for (mismatch 0.5 against 0.095), and the
  order of limits in appendix H is unstated. It also notes that no finite
  account is tracked." Source M1.1, M1.5. Narrows the word "all".
- **K13** (what the manuscript does not show: spontaneous seeding). Add the
  number: from empty, the first predictive slot is funded from the output
  reservoir with probability 0.999679 after a mean wait near 51,526 time
  units. Source M1.4.
- **K03** (generic channels are predictive; "not a statement about physical
  dynamics"). Add a pointer: K29 (thermal switch) is a physical dynamics in
  which it holds for any finite coupling, and I001 is a second.
- **K06** (efficiency cannot finance open-ended growth). Add supporting
  sources: the relay's yield ceiling (A04.8) and the nested ladder's power
  bound (M2.8).
- **K07, K08** (selection and construction separate; acceleration is not
  self-amplification). Add an instance, my reading: in M5 the population's
  greatest capacity rises to 11 or 12 while living pairs lose more
  components than they gain (M5.9), so the within-lineage term is negative
  and the rise is all selection and copying.
- **K12** (a matched intervention tests function; revised on `main` to
  state the role of the recovery protocol). Add two further templates from
  independent models: disconnecting an installed input from
  action at full cost (A03.5: 50.01% to 20.85%), and replacing an
  environmental record by an independent one of the same mass, ages, timing
  and cost (A05.6).

### Principles

- **P01.** The statement says the mean untouched return of the newly
  unlocked sources must "exceed one". In the source the threshold is the
  break-even power per unit of capacity, u = c + e·d, which is one only in
  the units used. Add the condition "at the resident's break-even": before
  the resident has depleted its sources the sign can be the other way
  (M2.5). Add to "open issue": the audit confirms that "any trait opening
  these sources gives the same answer"; nothing in the model is prediction
  (A04.1, M2.7).
- **P01 to P03.** "Implementations: 1 model, 2 independent solutions"
  becomes three independent solutions of one model: the legacy core ladder,
  the pooling solution (`02_Models/02_Nested_ladder/`), and the audit's
  enumeration of all resident sets (`03_Assignments/04_Ladder_audit/`).
- **P03** (the surviving set only loses members). Add that this belongs to
  nested access. In the partner model every simpler class persists as
  deeper ones arrive (M5.12, proved).
- **P04** (sustained depth is the least of a power, a coordination and an
  opacity ceiling). (a) The opacity ceiling has a derivation: host depth is
  at most 1 + ⌊1/ε⌋ when shallower parasites keep a fraction ε (M4.3). (b)
  The successor model gives a derived entry rule and ceiling on a different
  price scale (M5.2) and is a second implementation. (c) Strengthen the
  open issue: capacity rises while external harvest falls (M4.4), and
  without eavesdroppers the community earns more (M5.11). (d) The
  coordination sweep kept in the archive is the two-ceiling version, within
  about 2% over 13 settings; the "23 of 25" figure is from the three-ceiling
  version in `legacy/`.
- **P05** (a capability renews itself when lifetime return exceeds renewal
  cost). Narrow: "in the deterministic, seeded limit of the manuscript's
  model". Add to open issue: in a finite device a change can be afforded
  and sustained without being repaid over the interval (A03.7), a repaying
  change can be unaffordable at the moment of commitment (A03.1, A03.12),
  and near threshold the finite machine is mostly empty (M1.3).

### Entries added on `main` while this inventory was written

- **KL01** (at a single temperature information cannot return more than it
  costs; net gain needs a second source). The archive agrees and adds
  cases. The spring chain (K30) has two baths and pays only when the
  slowest mode's correlation exceeds their temperature ratio, with zero
  work at equal temperatures (M7.15). The thermal switch (K29) pays only
  through an assumed external port. The manuscript's machine has its
  optimum only under an externally provided supply (K14).
- **KL03** (Lee, Flack and Krakauer 2024). A06 section 06 reports the same
  paper in the same sense. No correction.
- **KL05** (a derived curve of return against bits for replicators). K33
  would be a second derived curve, for a different physical setting, with
  work as the return.
- **P07, P08** (from I001: information about a location's future is held
  elsewhere in a moving medium; consumption leaves a record specific to
  past presence for a finite time). A05 is a hand-built counterpart to
  P08: a record of use with a transport-set lifetime (mean age 1/(1 − s)
  ticks), in which the record's present balance makes older observations
  redundant (A05.8). It was built independently of M01 and could serve as
  the second model rule 6 asks for, for the narrow statement that a record
  of finite lifetime carries what a reader would otherwise have to
  remember. It cannot support a physics-alone claim.
- **X08** (comparing subsystems and medium at the ceiling set by the
  drive). The archive's common-task tables have the same feature in their
  first row: before consumers every record length sits at the ceiling of
  0.531 bits (A04.4, A05.5), and the informative comparisons are the later
  rows, off the ceiling.

### Dead ends

- **X01.** Add sources: the square-root counterexample is derived in
  `02_Models/02_Nested_ladder/ladder_of_gradients.pdf`, p. 4; and a fitted
  exponent of 0.499 of depth against supply across runs "says nothing by
  itself about speed through time" (M4.2).
- **X02.** Now three independent instances: the nested ladder (M2.4), the
  priced ladder (M3.3) and the reach ladder (M7.6, entry blocked at cue
  fidelity 0.90 while 2 to 6 bits persist if introduced).
- **X03.** Add the number: a depth-1 host with an unreadable output invades
  whenever hiding costs less than 8 at A = 320 (M4.5).
- **X04** ("without eavesdroppers the coordination model stays at depth
  one"). Narrow for the successor model: with eavesdroppers removed the
  sustained depth is 0 in the main family and 1 in the preliminary one
  (mean 0.002 bits), but against eavesdroppers frozen at zero memory depth
  5 is sustained in both (M5.4, `all_cases.csv`). Capacity beyond that
  needs eavesdroppers that change.
- **X06.** Add source: a barrier of 51.8 kT for one year "is a barrier
  height ... It gives no universal maintenance price or bit per atom rule"
  (M7.18).
- **X07** (a first model of foraging agents with heritable rules). No
  change. For reference, A03 is an archive design with variation but no
  heredity and with the observer outside the dynamics.

### `legacy/README.md`

- "The probe shows the relay model caps at depth 3." This holds for the
  original rule and prices. Stored results in the A05 kit show the relay
  with a flat per-head charge sustaining depth 4 at supply 5,000 (A05.11),
  and an unreviewed variant with a different relay rule reaches depth 4
  (E5). Both are my reading. Suggested wording: "stops at depth 3 at the
  settings tested".
- Priced ladder row, "returns come from a physical bound on correlated
  signals". Add: the model credits that bound as income, so the information
  score enters growth directly and removing the observer's calculation
  would change the dynamics (A04.2). The relay and the trace model share
  this.
- "Several of the notes above also appear there, sometimes in a later
  version." Exactly: the ladder, priced-ladder and coevolution notes have
  identical text in both places; the thesis note in the archive is a longer,
  four-page version; `coord.c` in the archive is an earlier version without
  the leak parameter.

### `log/proposals.md`

- **N003** says it was "proposed against a model from the separate pass
  that is not in this repository". The model is now in the repository:
  `03_Assignments/05_Environmental_traces/materials/` (tests pass). The
  proposal itself is written out, with its baseline numbers and stopping
  rule, in `03_Assignments/06_Literature/traces_and_prediction_06.md`,
  sections 09 and 10.

## 5. Models that could serve as a second, independent implementation

| To check | Archive model | Why it is independent | Caveat |
| --- | --- | --- | --- |
| An estimator of memory and predictive information (as used in I001) | Thermal switch, `prediction_limits.py` (`tracking`, `sensor_test`); closed form K29 | Analytic answer for a Markov drive at any lead | Two states only |
| The same, for records of several symbols and for excess entropy | Stationary binary signals in `priced_relay.py` and the audit's `audit.py`; exact W(k) and past–future information | Exact stationary laws by linear algebra, recomputed two ways | Discrete, synthetic |
| A measurement of what an environmental record holds (I001's third result; D004) | Trace model, `03_Assignments/05_Environmental_traces/materials/trace.py` and `independent.py` | Hand-built, exact-rational second method; the record is provably a sufficient statistic | Income equals the score, so use it for measurement checks, not for claims about persistence |
| A function test by ablation (K12) | A03 receiver: disconnection control and matched donor | No heredity; observer outside the dynamics; exact probabilities | Designed device |
| K09 to K11 | `reinvestment_checks.py` | Rebuilt from the manuscript's stated parameters without its code | Same model |
| P01 to P03 | `ladder_checks.py`; `audit.py` | Pooling solution; enumeration of resident sets | Same model |
| P04 | `assembly.cpp` (stochastic, integer work accounts); `05_Exploratory/Frontier/pilot.py` (deterministic) | Different construction and price scale from the legacy coordination model | Same author family; `pilot.py` unreviewed |
| Any curve of return against information (leaf 1.1) | A01a engine, closed form K33 | Independent of every ladder model; reviewed | Gross work only |
| Reach measurements (leaf 4) | Reach ladder M7a, exact extents | Derived answers for two laws of motion | Unreviewed |

## 6. Bearing on proposals N001 to N004

**N001 (three consequences of exploiting a gradient: energetic,
ecological, informational).** The archive separates all three by
intervention, in different models.

- Energetic alone: A03 holds the opportunity fixed (A03.6) and varies only
  the surplus. Result: it helps establishment once and is fungible (K16).
- Ecological alone: A02 changes the value of a later forecast with no
  transfer of proceeds and no change in what is predictable (K21).
- Ecological against informational: A05's crossed arms (K24). The changed
  opportunity is what makes more memory pay; the evidence in the record
  makes it pay less.
- A06's summary sentence states the split: "the proceeds, the evidence and
  the opportunity may reach different parties."

This supports writing the three-way split into section 3. It also gives a
warning: in every archive case the ecological consequence was loss
avoidance (AP1).

**N002 (three frontiers: predictive capability, internal complexity,
distributed complexity).** Three archive results show them moving apart.

- Internal capacity down while the reader still wins: A05.7 (K25).
- Best subsystem's score up while the environment's predictability falls:
  A04.4 (K22).
- Greatest capacity up while the mean falls: M5.10 (K20).
- Predictive information up while extent per bit falls: M7.1 (K27).

Each is one model. Together they are a case for the distinction and for
the common-task rule below.

**N003 (when does remembering beat looking again?).** Fully specified in
A06, sections 09 and 10, against A05's final population, with a baseline
table and a stopping rule, and never run. The model and its tests are in
the repository. Two cautions for anyone scheduling it: the model's income
is the information score, so under rule 7 a result from it can claim only
existence within a hand-built model; and the designs and prices are
supplied. K25 is its starting point: with independent readings at 0.05,
looking again wins.

**N004 (literature leads).** The four leads are in A06 with page-level
locations: external memory substituting for internal (Martin et al. 2026,
a preprint, A06 section 04); complementing it (Czaczkes et al. 2011,
section 03); organisms changing the memory their environment rewards (Lee,
Flack and Krakauer 2024, section 06); correlated measurements in cellular
sensing (Govern and ten Wolde 2014, section 08). A06 also lists 17 further
sources and a bibliography of 18 entries. None was opened for this
inventory. They belong to request L002.

## 7. Methods the archive tested that the current loop could reuse

These are not results. They are offered for `templates/` or `lib/`.

1. **Common-task scoring** (A04.4, A05.5). Score every subsystem on every
   stage's environment, with the forecast refitted, and report the
   environment's own predictability beside the subsystems'. Then split each
   change into "the subsystem changed" and "the task changed" (A04.5).
2. **Frozen-history control** (A04.6, A05.6). Hold the environment's law as
   it was at a given stage while everything else continues.
3. **Independent-record substitution** (A05.6). Replace the environmental
   record by one from an independent history with the same mass, ages,
   timing and cost.
4. **Paired keep-or-divert with a matched donor** (A03.3). Same future,
   same candidate; one arm loses its surplus; a third arm gets the same
   amount from elsewhere. The gain is Pr(B0 < W + D ≤ B) (A03.14).
5. **The fixed-supply control for any reinvestment optimum** (M1.2).
6. **Removing forecasting with variation preserved** (M5.8), as against
   removing reinvestment and variation together (AX5).
7. **The archive's test of necessity**: "one feasible rival that reaches
   the target can defeat the claim. Necessity requires an informed strategy
   that succeeds and a bound that rules out every simpler rival under the
   same constraints." Applied in A01a, A02a and A03.4.

## 8. For `literature/`, not for the ledgers

- A01b's reading of Cremer et al. (2019), with the review's narrowing
  (A01.7 to A01.9).
- A06 as a whole, and its bibliography
  (`03_Assignments/06_Literature/traces_and_prediction_06.bib`).
- The candidate cases screened in A01a and A01b (chemotaxis, marine uptake,
  yeast, a bead ratchet, a piston, honeybee dances, cyanobacterial clocks),
  each with the quantity its source stops at.
- The experimental ingredients cited in A05 (bumblebee footprints, ant
  trail marks).

## 9. The six results flagged during this task

A separate comparison reported six archive results as absent from the
ledgers. Each was checked in the files. Where the files support less than
the label suggests, that is said.

| Flagged result | Where inventoried | Proposed entries | What the files support |
| --- | --- | --- | --- |
| Memory against a trace (A05) | A05.7 to A05.9 | K25, AP4, AX3 | Supported. The winner depends on the cost of a reading; samples were independent draws; income equals the score. Not reviewed. |
| Crossed interventions separating opportunity from evidence (A05, A04) | A05.6; A04.6, A04.7 | K24, K22 | Supported. The report describes the arms separately; setting them side by side is my reading of the stored results. |
| Common-task scoring (A04, A05) | A04.4, A04.5; A05.5 | K22, K23, AX1; method 1 | Supported, and it reverses the relay's headline. |
| Matched investment and opportunity (A03) | A03.3, A03.6, A03.9 | K16 to K18, AP2, AP3, AX4 | Supported and reviewed. The opportunity is matched by being left unchanged, so feedback from exploitation to opportunity is untested there. |
| A reinvestment-removal test (M5) | M5.4 to M5.8 | K19, AX5 | The test exists and gives depth 1. It is confounded with removing variation, as the writeup says. Other conditions in the same package reach the ceiling with no reinvestment. Unreviewed. |
| A ladder generated from one law of motion, with a measured reach (M7) | M7a | K26 to K28, AP5 | The grading of the ladder is derived from the law of motion. The reward at each horizon, the finite set of horizons, the types and their order of introduction are prescribed. Reach is computed from derived guarantees under a definition given in the same note. Unreviewed. |
