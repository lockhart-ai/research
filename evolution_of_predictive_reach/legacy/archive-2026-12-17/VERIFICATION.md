# Verification of the proposed ledger entries from the archive

Task A003. Written 17 December 2026 on branch `ledger/A003-archive-integration`
by a verifier who did not write the proposals.

`PROPOSED-LEDGER.md` proposed known results K14 to K34, candidate principles
AP1 to AP6, dead ends AX1 to AX9 and corrections to existing entries. Each was
checked here against the archive file it cites. Only what was confirmed in the
source was entered in the ledgers. Paths are relative to this folder,
`legacy/archive-2026-12-17/`.

## How each entry was checked

- The cited PDF, markdown or code was opened and the claim found in it. PDFs
  were read as text (`pdftotext -layout`).
- Where a result file carries the number, the number was read there:
  `curves.csv` (M1), `all_cases.csv` (M5), `results/validation.txt` (M7),
  `coordinator_check.json` (A03), `results.json` (A04, A05), `sweep.csv` (A05).
- The packages' own check scripts were run in a scratch copy outside the
  repository with `python3 -I`, each under two minutes, no network (list at
  the end). A pass means the script's assertions held and its printed numbers
  match the stored outputs. It is a rerun, not a replication.
- The superseded programme editions were not read.

Status words: **verified**; **verified with correction** (the correction is
stated and is what was entered); **not verified** (not entered).

Strength of evidence uses the inventory's words. "Derived" is a written
derivation or an exact deterministic calculation. "Simulated" is the author's
own numerical work. "Independently audited" is a recomputation by someone
other than the author, or by a method sharing no code. "Reviewed" means a
review verdict is recorded in the archive.

## Counts

| Group | Proposed | Verified | Verified with correction | Not verified |
| --- | ---: | ---: | ---: | ---: |
| Known results K14 to K34 | 21 | 17 | 4 | 0 |
| Candidate principles AP1 to AP6 | 6 | 4 | 2 | 0 |
| Dead ends AX1 to AX9 | 9 | 7 | 2 | 0 |
| Corrections and cross-references (section 4) | 28 | 23 | 4 | 1 |
| Total | 64 | 51 | 12 | 1 |

Strength of evidence was downgraded for K14, K15 and K34, and qualified for
K16 to K18. Five proposed known results rest on unreviewed numerical work by
their own author and were entered as candidates in `log/principles.md`, not
as known results: K19, K23, K24, K25 and K28. The partner-model half of K20
went the same way.

## Proposed known results

| ID | Claim, in one line | Source checked | Status | Correction or note | Strength of evidence found | Entered as |
| --- | --- | --- | --- | --- | --- | --- |
| K14 | With supply of returns held at a matched external constant, net output peaks at zero reinvestment (14.89 against 7.45 at one half) | `02_Models/01_Self_financing/reinvestment_review.pdf` p. 1; `curves.csv` row for 0.0; script output | verified | The external rate (0.985156) matches the reference case's net packet current at a fraction of one half only. | **Downgraded.** Proposal says independently audited. The reference case is an independent reconstruction; the fixed-supply control is the reviewer's own added calculation (exact stationary solution) and nobody else in the archive checked it. | K14 |
| K15 | Near threshold the finite machine is mostly empty (3.66 slots against 33.33; none 85.45% of the time); from empty the first slot is funded by the output reservoir (probability 0.999679, mean wait 51,526) | same review p. 2; script output (`prob_zero` 0.8545, `via_reverse_copy_and_build` 0.999679, `expected_time` 51526.1) | verified with correction | The first-passage figures are computed at a reinvestment fraction of 0.50, not 0.30. The proposal runs the two together. | **Downgraded**, as K14. The first-passage probability has a closed form in the review. | K15 |
| K16 | Keeping a first forecast's surplus raises the chance of sustaining a better setting from 8.43% to 20.84%; an equal transfer from a donor restores 20.84% exactly; the gap shrinks to 0.14 or 0.25 points with a longer trial or a larger reserve | `03_Assignments/03_Financing/materials/assignment_03_memo.md`; `assignment_03_review.pdf` pp. 1–2; `coordinator_check.json` | verified | None. | Derived (exact propagation), simulated (400,000 histories), independently audited (coordinator's separate calculation). Reviewed by the coordinator; the research log holds no joint review verdict for this assignment. | K16 |
| K17 | Affordable is not repaid (6.34F return against 19.8F cost, payback 662 packets); information rises 0.189 to 0.717 bits over 1 to 6 inputs while surplus peaks at two | memo; review p. 8 (coordinator's table); `coordinator_check.json` (`payback`) | verified | None. | As K16. | K17 |
| K18 | At the second edit, keeping the surplus adds 0.85 points to a third input and removes 4.89 points of successful reversion (net −4.04); 0.62 under a trial-must-pay rule | memo, "the second intervention"; review p. 2; `coordinator_check.json` | verified | None. | As K16. Monte Carlo −4.114 ± 0.072. The alternative rule assumes a free meter. | K18 |
| K19 | In the partner-and-eavesdropper model the ceiling is set by an entry rule (12 at S = 620, B = 15.5); purchases off gives 1 "by construction"; birth-variation variants reach 12 with no purchases (16 of 16); with the receiver's information removed there, 0 (8 of 8) | `02_Models/05_Predictive_frontier/predictive_frontier.pdf` pp. 4, 7; `all_cases.csv` rows `parts`, `parts_off`, `parts_general`, `paired`, `split`, `blind`; `assembly.cpp` lines 81–116 | verified | The birth-variation comparison is the inventory's reading of the summary table, not a comparison the writeup makes. The code confirms it: `paired` keeps birth variation and buys nothing; `blind` sets success to 2^−n and keeps variation. | Entry rule derived (960 cases, script passes). Runs simulated by the author with an internal accounting audit. No independent audit, no review. One-seed reruns here agree (12, 0, 12, 1, 1, 11). | **P15** (candidate), not a known result |
| K20 | In both arms-race models capacity rises while the simplest persist, the mean falls and the community captures less | `02_Models/04_Coevolution/coevolution_review.pdf` pp. 1–4, `results/verified.txt`; `predictive_frontier.pdf` pp. 1, 5, 7, 8; `all_cases.csv` | verified | Split by strength. The host–parasite half is derived and checked against 102 runs. The partner half is unreviewed simulation. | Host–parasite: derived by an independent reviewer of the supplied simulation; no review verdict. Partner model: simulated, unreviewed; persistence of all classes derived for the matched system only. | **K20** (host–parasite half); **P16** (partner half) |
| K21 | Using a forecast can raise the marginal value of information for a later user (at least 0.00925 per pulse; 4.61%) while both users' returns fall; vanishes or reverses with geometry; a passive element reproduces the second effect | `03_Assignments/02_Optics/assignment_02a.md`, `assignment_02b.md` (line 86); research log, "02a", "02b", "02r" | verified | None. | Derived with bounds, independently audited (coordinator), reviewed (joint review "02r"). | K21 |
| K22 | In the relay the deepest resident's score rises (0.0405, 0.1533, 0.3131 bits) while what the whole past offers falls (0.5310, 0.4663, 0.3688, 0.3247); frozen, simpler communities end with more bits and power | `03_Assignments/04_Ladder_audit/ladder_audit_04.pdf` pp. 4–6; `materials/results.json` (`common`, `branches`) | verified with correction | Past–future information does not fall throughout: it is 0.5310 before consumers and 0.8920, 0.8763, 0.6727 after, so it is above its starting value at every stage. What falls at every stage is next-symbol predictability. The frozen communities hold one record length each (2 alone, or 3 alone), not shorter records. | Independently audited (the relay's numbers recomputed by other methods). The frozen-history and common-task controls are the auditor's own, by exact stationary laws, analytic equilibria and a second integrator. Written for joint review; no verdict recorded. | K22 |
| K23 | With a record that decays by transport, a second stored symbol persists in 21 of 100 settings at supply 320 and a third in none; at 5,000 a 2-then-3 sequence in 5 of 100; the second creates the third's advantage in 1 of 400, and there it is dispensable | `03_Assignments/05_Environmental_traces/marks_and_memory_05.pdf` pp. 1, 3–5; `materials/sweep.csv` (recounted: 27/21/0/0 and 27/12/5/1); `results.json` (`bypass`) | verified | None. | Derived (age structure) and simulated by the author; forecasts recomputed by the author's second method (`independent.py`, shares no code). No independent audit, no review verdict. | **P17** (candidate), not a known result |
| K24 | A second stored symbol grows at +0.0854 live, +0.1820 with the reader's sample withheld, −0.5000 with independent marks, −0.4423 if the carrier follows marks | same report pp. 3–4; `results.json` `reference.single` arms `live`, `identical_charge_no_cue`, `donor`, `follow` | verified | The side-by-side reading (opportunity against evidence) is the inventory's. The four arms and rates are in the stored results. The independent-marks arm also changes overall predictability, as the report says. | As K23. | **P18** (candidate), not a known result |
| K25 | With samples at 0.05 a one-symbol reader with eight samples displaces deeper memories while holding less (0.0128 against 0.0161 bits); at 0.50 the winners store two or three symbols and take no samples | same report p. 6; `results.json` `price` | verified with correction | The stored price grid places the crossover far below 0.50: the winner changes between 0.05 and 0.10 per sample at supply 320, and between 0.10 and 0.15 at 5,000. A stored symbol costs 1. The proposal quotes only the two ends of the grid. | As K23. Sufficiency of the record's balance is derived. | **P12** (candidate, merged with AP4), not a known result |
| K26 | Under one shared law of motion a b-bit record guarantees 2^b − 1 catch times; with independent laws six bits guarantee three; no record can invade in the independent world, one bit gains +0.100 in the shared one; the advantage needs the question to come after the record | `02_Models/07_Prediction_limits/prediction_limits.pdf` pp. 3, 6; `results/validation.txt` | verified | None. | Derived; checked by the author's script. Not audited, not reviewed. | K26 |
| K27 | Reach rises iff ΔL/ΔB > L/B, which invasion does not test; one independent bit lowers reach from 8 to 4.5; summed information is at most B + C(Y) | same note p. 2 | verified | None. | Derived. Not audited, not reviewed. | K27 |
| K28 | The prescribed supply profile decides how far a community climbs (8, 7, 6, 2 bits for α = 0, 1, 1.5, 2); first bit enters iff fidelity exceeds 10/11; at 0.90 entry is blocked though 2 to 6 bits persist if introduced | same note pp. 4–5; `results/validation.txt` (reach 31.875, 18.14, 10.5, 1.5) | verified | None. | Entry threshold derived. Equilibria simulated by the author with assertions. Not audited, not reviewed. | **P19** (candidate), not a known result |
| K29 | A thermal two-state switch coupled to a telegraph drive holds predictive information before any use: C = γ·tanh(J/kT)/(γ + 2r), closed form for the information at lead τ, drive power 2rJC | same note p. 8; script `sensor_test` (7 × 3 = 21 parameter sets) | verified | None. | Derived; checked by the author's script against the four-state generator. Not audited, not reviewed. | K29 |
| K30 | In a two-bath linear chain a record pays iff the slowest mode's squared delayed autocorrelation exceeds T_cold/T_hot; from zero, sensor alone or actuator alone loses, a joint change can grow | same note pp. 9–11; `results/validation.txt` | verified with correction | The proposal's reading that a first paying record needs a reserve is too strong. The note says "initial losses need a reserve. a local coupling can start positive": a matched coupling that senses and acts at one site pays from the start at 22 of 32 placements (at most 0.00114 kT_hot per cycle). The 64 starts that all lost work first were random, unmatched ones. | Derived. The 64 starts and the placements are the author's simulation. Not audited, not reviewed. | K30 |
| K31 | Two bounds from information to work, with conditions; summing the first over uses of one record counts one resource repeatedly | `02_Models/06_Thesis/predictive_information_thesis.pdf` p. 2; `prediction_limits.pdf` p. 7 | verified | Standard results. Confirmed that the notes state them with these conditions. Not checked against the literature here. | Derived in the notes. | K31 |
| K32 | On a fixed task the best return is concave in the information budget; three things this does not cover | thesis note pp. 3–4; `prediction_limits.pdf` p. 7; `harvest_checks.py` | verified | None. | Derived; mixture result checked by linear programming (author). Not audited, not reviewed. | K32 |
| K33 | For a run-and-tumble particle in a movable trap the greatest gross work per stroke is 0.2361·E0·E[m²]; zero without information; sign of the reading gives 97.8% of the full reading | `03_Assignments/01_Cues/assignment_01a.pdf`; research log, "01a" and its calculation record | verified | That the two bounds give the whole curve (exact to 0.843 bits, an upper bound above) is the inventory's reading; the log supports it. | Derived, independently audited, reviewed (log, "01a"). | K33 |
| K34 | Three exact results for the nested sequence: depletion can reverse selection; expected coexisting types is H_K; total upkeep equals replenished power | `02_Models/02_Nested_ladder/ladder_of_gradients.pdf` pp. 3–5; `ladder_checks.py`; audit p. 2 | verified | None. | **Slightly downgraded.** Derived. The audit confirms the survivors and one worked example of (a); it does not recompute (b) or (c). (b) has the author's simulation. | K34 |

## Proposed candidate principles

| ID | Statement, in one line | Sources checked | Status | Correction or note | Strength found | Entered as |
| --- | --- | --- | --- | --- | --- | --- |
| AP1 | Where one predictor's activity raises the return to further prediction, it does so by lowering what simpler predictors get; nobody's return rises above what the undisturbed environment offered | K21, K22, K23, K20, K19 sources | verified | A pattern across six hand-built models. Each instance confirmed: both later returns fall (optics); gross power 59.56 against 168.92 (relay); 3.05 against 168.82 (trace); 160.92 against 168.92 (host–parasite); 53.34 against 77.17 (partners). | Instances range from reviewed (optics) to unreviewed (partners, trace). The pattern as a whole was not reviewed. | P09 |
| AP2 | What a surplus can establish depends on the reserve held at commitment, not on how it was earned | A03 memo (matched donor, timing, the expression Pr(B0 < W + D ≤ B)); `all_cases.csv` `parts_general`, `parts_origin` | verified | None. | A03 reviewed; the partner-model instance is unreviewed. | P10 |
| AP3 | Means that make a new capability affordable make the loss of a working one affordable too, unless acceptance is tied to the trial's own return | A03 memo, "the second intervention"; review p. 2 | verified | None. | One model, reviewed by the coordinator. | P11 |
| AP4 | A subsystem holds a record internally only where an independent reading of the environmental record costs more than holding it | A05 report p. 6; `results.json` `price` | verified with correction | "Costs more than holding it" is not what the stored grid shows. The internal record already wins when a reading costs 0.10 (supply 320) or 0.15 (supply 5,000) against 1 for a stored symbol. Restated: the price of a reading decides, with the crossover at those values. | One model, unreviewed. | P12 (with K25) |
| AP5 | A record that serves many forecasts pays over separate records only when it must be made before its use is known and the forecasts share a regularity | `prediction_limits.pdf` pp. 6, 16 | verified | None. | Derived in one model, unreviewed. | P13 |
| AP6 | From no capability a first paying step requires a matched change in two parts; either part alone loses | `prediction_limits.pdf` p. 11; `predictive_frontier.pdf` p. 6 | verified with correction | The partner model does not support "requires". Its deficits (0.5 and 6.25) are for a six-bit pair stepping down, not a first step, and its main runs climb through one-sided purchases. One implementation, not two. | Derived in the spring chain; unreviewed. | P14 |

## Proposed dead ends

| ID | What was tried | Sources checked | Status | Correction or note | Entered as |
| --- | --- | --- | --- | --- | --- |
| AX1 | Reading the rise of the best resident's score in the relay as accumulation | audit pp. 1, 5, 6; `results.json` | verified with correction | "The environment's predictability falls at every stage" holds for the next symbol. Past–future information is above its pre-consumer value throughout (see K22). | X10 |
| AX2 | An assigned delay as the explanation of why a further forecast keeps becoming valuable | audit p. 4; A05 report pp. 1, 5; `sweep.csv` | verified | None. | X11 |
| AX3 | Assuming a useful environmental record selects for a longer internal one | A05 report p. 6 | verified | Holds at 0.05 per sample; reverses by 0.10 or 0.15 (see K25). | X12 |
| AX4 | Inferring durable accumulation from changes becoming more affordable | A03 memo; review p. 2 | verified | None. | X13 |
| AX5 | Disabling purchases as the test of whether reinvested earnings drive the climb | `predictive_frontier.pdf` p. 7; `all_cases.csv`; `assembly.cpp` | verified | Unreviewed simulation; the comparison with birth variation is the inventory's reading, confirmed in the code. | X14 |
| AX6 | Front speed or population at an observer-chosen time as evidence that prediction is necessary for capturing work | `03_Assignments/01_Cues/assignment_01b.md`; research log, "01b" | verified with correction | "With unlimited time waiting equalises the total" was the memo's submitted claim. The review did not accept it: conversion losses and upkeep could still differ. Dropped. | X15 |
| AX7 | Inferring an upstream forecast from a downstream rise in the value of information | `assignment_02b.md` line 86; log, "02b" | verified | None. | X16 |
| AX8 | Counting capacity as predictive information | thesis note p. 4; A03 memo, "redundant signals"; A05 report p. 6 | verified | None. | X17 |
| AX9 | Summing a record's information over many targets as a work budget | `prediction_limits.pdf` pp. 2, 7 | verified | None. | X18 |

## Proposed corrections to existing entries

| Entry | Proposed change | Source checked | Status | Correction or note | Applied |
| --- | --- | --- | --- | --- | --- |
| K09 | Seeded deterministic limit; finite network mostly empty at 0.30 | review p. 2; script | verified | | Yes |
| K10 | Optimum needs supply that grows with predictive slots; finite optimum 0.50409, gain 0.014% | review p. 1; script (`percent gain` 0.01378) | verified | | Yes |
| K11 | Review accepts the construction at mean power; first cycle after a switch unaccounted (0.5 against 0.095); order of limits unstated; no finite account tracked | review p. 3 | verified | | Yes |
| K13 | First slot funded from the output reservoir with probability 0.999679, mean wait 51,526 | review p. 2 | verified with correction | At a reinvestment fraction of 0.50. | Yes |
| K03 | Pointer to K29 and I001 | `prediction_limits.pdf` p. 8 | verified | | Yes |
| K06 | Supporting sources: relay yield ceiling, nested-sequence power bound | audit p. 6; ladder note p. 5 | verified | | Yes |
| K07, K08 | Instance: greatest capacity rises while living pairs lose more components than they gain | `predictive_frontier.pdf` p. 7; `all_cases.csv` | verified with correction | The counts are components, not predictive bits; the package README notes a lost component need not remove a bit. Unreviewed simulation. That the within-lineage term is negative is the inventory's inference. | Yes, with the caveat |
| K12 | Two further templates: disconnection (50.01% to 20.85%); independent-record substitution | A03 memo; A05 README, "matched interventions" | verified | | Yes |
| P01 | Threshold is u = c + e·d (one in the units used); holds at the resident's break-even; any trait gives the same answer | ladder note pp. 1, 4, 5; audit p. 2 | verified | | Yes |
| P01 to P03 | Three independent solutions of one model | `ladder_checks.py`; `audit.py` (enumeration of 64 resident sets) | verified | | Yes |
| P03 | Belongs to nested access; in the partner model every simpler class persists | `predictive_frontier.pdf` p. 8 | verified | Proved for the matched system without mutation or conversions. | Yes |
| P04 | (a) derivation of the opacity ceiling; (b) successor model as second implementation; (c) capacity rises while harvest falls; (d) archived sweep is the two-ceiling version | `coevolution_review.pdf` p. 3; `predictive_frontier.pdf` pp. 4, 9; `original/original.txt`; `legacy/coord_sweep.py` | verified with correction | (a) The bound 1 + ⌊1/ε⌋ is derived for the host–parasite model, not the coordination model, whose ceiling 1 + 1/leak has the same form. (b) The partner model is a successor built from the coordination files, not an independent construction, so it does not count toward rule 6. (c), (d) as proposed. | Yes |
| P05 | Narrow to the seeded deterministic limit; add three points to the open issue | review p. 2; A03 memo | verified with correction | "A repaying change can be unaffordable at commitment" is not shown: the A03 change does not repay within its window. Replaced by what is shown: whether a change is saved is set by the reserve at commitment (13.42% against 25.37%). | Yes |
| KL01 | The archive agrees: spring chain, thermal switch, fixed-supply control | `prediction_limits.pdf` pp. 8, 11; review p. 1 | verified | | Yes, as a pointer |
| KL03 | The literature review reports the same paper in the same sense | `03_Assignments/06_Literature/traces_and_prediction_06.md` section 06 | verified | No change proposed. The paper itself was not opened. | No change needed |
| KL05 | K33 is a second derived curve | as K33 | verified | | Yes, as a pointer |
| P07, P08 | The trace model could serve as the second model rule 6 asks for | A05 report p. 2; README | **not verified** | Claim stronger than the source. In the trace model each consumer leaves one unit of residue by rule, so a record of use is assumed, not found. The facts are right (mean age 1/(1 − s) ticks; the balance makes older observations redundant), but the model cannot count as a second implementation of P08. | Note added to P08 saying so |
| X08 | First rows of the common-task tables sit at the 0.531 ceiling | audit p. 5; A05 report p. 4 | verified | Cross-reference only. | No change needed |
| X01 | Sources for the square-root counterexample and the 0.499 exponent | ladder note p. 4; `coevolution_review.pdf` p. 1 | verified | | Yes |
| X02 | Three instances | ladder note p. 3; priced ladder review p. 1; `prediction_limits.pdf` p. 5 | verified | Three models from one workstream. | Yes |
| X03 | Hiding invades whenever it costs less than 8 at A = 320 | `coevolution_review.pdf` p. 4 | verified | | Yes |
| X04 | Without eavesdroppers 0 or 1; against eavesdroppers frozen at zero memory, 5 | `all_cases.csv` rows `parts_alone`, `no_observer`, `parts_fixed`, `fixed_observer` | verified | Unreviewed simulation. | Yes |
| X06 | 51.8 kT is a barrier height, not a maintenance price | `prediction_limits.pdf` p. 13; `validation.txt` | verified | | Yes |
| X07 | No change | | verified | | No change needed |
| `legacy/README.md`, relay "caps at depth 3" | Holds for the original rule and prices | `03_Assignments/05_Environmental_traces/materials/results.json`, `scan_hit.single.relay_charge` (depths 1 to 4 sustained, fourth entering at +5.1158); `05_Exploratory/Relay_variants/dyn_tmp.py` | verified | The second source is an unreviewed script with no stored output; rerun here, it reaches depth 4 under a uniform relay rule at supply 5,000. | Yes |
| `legacy/README.md`, priced ladder row | Income equals the information score | audit p. 3 | verified | | Yes |
| `legacy/README.md`, duplicated notes | Three notes identical in text; thesis note longer in the archive; archived `coord.c` lacks the leak parameter | text of both copies compared; `coord.c` compared | verified | | Yes |
| N003 | The model is now in the repository; the comparison is written out and was never run | A05 `materials/` (8 tests pass); `traces_and_prediction_06.md` sections 09, 10 | verified | | Status cell updated |

## Notes on proposals N001 to N004 (section 6 of the proposals)

Checked as statements of fact, not as recommendations. The Status cells in
`log/proposals.md` carry only the facts. None of the four is resolved here.

- N001: the three consequences are varied separately in three hand-built
  models (K16, K21, P18). Confirmed.
- N002: four results in which the quantities move apart (P12, K22, P16, K27).
  Confirmed, each in one model.
- N003: see the table above.
- N004: the four leads are cited in the archive's literature review, in
  sections 04, 03, 06 and 08, with an 18-entry bibliography. Confirmed that
  the citations are there. No source was opened.

## What the proposals missed or got wrong

1. **K15 and the K13 correction mix two settings.** The emptiness figures are
   at a reinvestment fraction of 0.30. The first-passage figures are at 0.50.
2. **K22 and AX1 overstate the fall in predictability.** Past–future
   information starts at 0.5310 bits before consumers and is 0.8920, 0.8763
   and 0.6727 after each stage. Residents' activity raises it above the
   untouched signal's value and it then declines. Only next-symbol
   predictability falls at every stage. The audit says so on p. 5.
3. **K25 and AP4 miss the crossover.** `results.json` holds a grid of six
   sample prices. The internal record wins from 0.10 per sample at supply 320
   and from 0.15 at 5,000, a tenth to a seventh of the cost of a stored
   symbol. Under the independent-marks arm at 0.05 the eight-sample reader
   also wins.
4. **K30's reading is too strong.** A matched local coupling pays from the
   start at 22 of 32 sites. Only unmatched starts lose first.
5. **AP6 counts the partner model as a second implementation.** It is not
   one: see the table.
6. **P04(a) attaches the leak bound to the wrong model, and P04(b) counts a
   successor as independent.**
7. **AX6 keeps a claim the review rejected** (waiting equalises total work).
8. **P07 and P08: the trace model assumes its record.** It cannot be the
   second model for P08.
9. **Strength of evidence for M1.** The proposals call K14 and K15
   independently audited. Only the reproduction of the manuscript's reference
   case is. The two controls and the first-passage calculation are the
   reviewer's own additions.
10. **Not proposed, noticed while checking P01 to P03.** The pooling solution
    gives p_j = S_j·u/M_j inside a pooled block, so it is the block's mean
    return that sits at break-even, not each source's. P02 says claimed
    sources are "held at a return of exactly one", which is exact only where
    each block is a single source (strictly decreasing supplies). Source:
    `02_Models/02_Nested_ladder/ladder_of_gradients.pdf` p. 2. P02 was left
    unchanged; this is for the next assessment.
11. **The archive's original coordination sweep shows depth 2.00 and 2.74
    without eavesdroppers** (`02_Models/05_Predictive_frontier/original/original.txt`,
    controls), where X04 says depth one. That file measures the deepest class
    present, which mutation keeps above the resident. Not a contradiction,
    but X04's "stays at depth one" depends on the measure.

## Where each proposed ID went

| Proposed | Ledger ID | Ledger |
| --- | --- | --- |
| K14, K15, K16, K17, K18, K20 (host–parasite half), K21, K22, K26, K27, K29, K30, K31, K32, K33, K34 | same numbers | `log/known-results.md`, "From the archive of the earlier workstream" |
| K19 | P15 | `log/principles.md` |
| K20 (partner half) | P16 | `log/principles.md` |
| K23 | P17 | `log/principles.md` |
| K24 | P18 | `log/principles.md` |
| K25 | P12 (with AP4) | `log/principles.md` |
| K28 | P19 | `log/principles.md` |
| AP1, AP2, AP3, AP4, AP5, AP6 | P09, P10, P11, P12, P13, P14 | `log/principles.md` |
| AX1 to AX9 | X10 to X18, in order | `log/dead-ends.md` |

K19, K23, K24, K25 and K28 are left as gaps in the K series.

## Scripts run for this verification

| Package | Script | Result |
| --- | --- | --- |
| M1 | `reinvestment_checks.py` | pass; prints every number quoted for K14, K15 |
| M2 | `ladder_checks.py` | pass |
| M4 | `coevolution_checks.py` (exact part) | pass; matches `results/verified.txt` |
| M5 | `analysis.py`, `coexistence.py` | pass |
| M6 | `harvest_checks.py` | pass |
| M5 | `experiments.py --quick`, cases `paired`, `blind`, `split`, `build_off`, `parts_off`, `parts_general`, one seed | ran; sustained capacity 12, 0, 12, 1, 1, 11, as the summary table |
| M7 | `prediction_limits.py` | pass; matches `results/validation.txt` |
| A01 | `assignment_01a_check.py` | pass |
| A02 | `assignment_02a_check.py`, `assignment_02b_check.py`, `independent_audit.py` | pass, pass, ran (crossings 0.12216, 0.19130) |
| A03 | `coordinator_check.py` | pass |
| A04 | `test_audit.py` | pass, 7 tests |
| A05 | `test_trace.py` (quick) | pass, 8 tests |
| E5 | `dyn_tmp.py` | ran; unreviewed, no stored output to compare |

Not run: the full 356 runs of M5, the 102 simulation runs of M4,
`test_trace.py --full`, `receiver.py`, `validate.py`.
Not opened: any published paper the archive cites.
