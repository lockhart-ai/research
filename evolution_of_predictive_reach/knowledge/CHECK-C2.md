# Check C2: leaves 3.1 to 6.2 against their sources

18 December 2026. An independent pass over `Q3.1.md`, `Q3.2.md`, `Q3.3.md`,
`Q4.1.md`, `Q4.2.md`, `Q5.md` and `Q6.2.md` by a checker who did not write
them. Nothing outside `knowledge/` was edited, and `knowledge/README.md` was
not edited (its status table still says "not yet checked").

## How the check was done

Every statement carrying an ID or a citation was compared with the entry it
cites: `log/known-results.md`, `log/principles.md`, `log/dead-ends.md`,
`log/decisions.md`, `log/proposals.md`, `literature/alerts.md`, `map.md`,
`bibliography.md`, `leads.md`, the notes and the three reports, I001's
assessment and review, `legacy/README.md`, and the archive's `INVENTORY.md`
and `VERIFICATION.md`. One level further down, these were opened:

- the July manuscript, Section 5 (for what K09 and K10 assume);
- `predictive_frontier.pdf`, "why the simplest types persist" (for P03);
- `ladder_audit_04.pdf`, p. 5 (for the past–future figures in K22);
- I001's `report.md` and `review.md` (for the numbers behind P08).

The superseded programme editions were not read. No simulation was run and
nothing was searched on the web.

Counts of statements checked are approximate: rows and sentences of the
drafted page that carry an ID or a citation.

| Page | Checked (about) | Corrected | Removed |
| --- | ---: | ---: | ---: |
| Q3.1 | 48 | 14 | 0 |
| Q3.2 | 40 | 14 | 0 |
| Q3.3 | 53 | 13 | 0 |
| Q4.1 | 41 | 15 | 0 |
| Q4.2 | 28 | 10 | 1 |
| Q5 | 40 | 12 | 1 |
| Q6.2 | 36 | 7 | 1 |

## Changes common to all seven pages

- Provisional archive IDs replaced by final ones and "verification pending"
  removed. K19 is P15; the partner half of K20 is P16; K23 is P17; K24 is
  P18; K25 is P12; K28 is P19; AP1 to AP6 are P09 to P14; AX1 to AX9 are X10
  to X18.
- Results that are now candidates (P12, P15 to P19, and the general
  statements P09 to P11, P13) were moved out of "Established" into a block
  headed "Candidates, not established" at the top of section 3, each with
  its standing. Candidates from the legacy models and I001 (P01 to P04, P07,
  P08) stay in section 2, labelled as candidates, because their entries are
  derived exactly or were independently reviewed.
- The separate "Needs reading" section was folded into section 6, so each
  page has the six sections of the format.
- Items cited only by inventory number are marked "no ledger entry,
  unverified".

## Q3.1

Corrections (the page said; the source says):

1. "On a common task the signal's predictability falls at every stage
   (0.531, 0.466, 0.369, 0.325)." K22 and X10, as corrected on verification:
   that holds for next-symbol predictability only. Past–future information
   is 0.5310 before consumers and 0.8920, 0.8763, 0.6727 after. Confirmed in
   the audit, p. 5.
2. K23, K25 and K28 sat under "Established". They are P17, P12 and P19,
   candidates resting on unreviewed numerical work. Moved.
3. P01 to P03: "two independent solutions". `principles.md`: one model,
   three independent solutions.
4. P01: "invades when their mean untouched return exceeds one". P01: "one"
   is the break-even power per unit of capacity, and the condition is
   evaluated at the resident's break-even; before depletion the sign can be
   the other way (K34a).
5. K06: "it must pay through access to further supply". K06: prediction
   then pays only through additional harvesting, lower residual loss or
   lower operating cost; the need for access is the ledger's reading.
6. X02: cited to the legacy ladder alone. X02 now records three models from
   one workstream.
7. "A frozen, simpler community holding more bits." K22 and VERIFICATION:
   the frozen communities hold one record length each (2 alone, or 3 alone),
   not shorter records.
8. "Where the relay stops" was listed as a dispute between `legacy/README.md`
   (depth 3) and the inventory (depth 4). `legacy/README.md` was corrected
   under D014 and now states both. No longer a dispute.
9. "K01 and K02 can fail only for the part of the environment the subsystems
   alter." I001 review, novelty item 3: under the travelling drive the local
   variable is also outside the assumption, through a cause shared with the
   system's update. Added.
10. Alert C3: "measured curve", "designed foragers". The notes: both curves
    are simulated; one agent is a forager, the other a chemotactic cell.
11. Model table. Added what the sources state and the page omitted: relay
    types are introduced by hand; in the trace model each consumer deposits
    by rule (so the record is assumed, VERIFICATION on P08); the nested
    ladder has no variation process; K26's derivation has a single observer
    and its community results have heritable types.
12. Section 6: "our reading is that this is why it stops after one step".
    No source says so. Kept as the question's motivation and labelled a
    hypothesis of the page, in no source.
13. C13 was cited for "the number of memory states used jumps". The alert
    does not say that; the note `still2022-szilard` and the L003 report do.
    Citation corrected.
14. Strength words: K32 and K26 "derived" became "derived; author's check
    only"; K34(a) gained "the audit confirms one worked example"; K22
    "independently checked; not reviewed" became the ledger's "independently
    audited; no review verdict".

Removed, then restored: the suggestion to read Goldford et al. 2018 and
Marsland et al. 2019, which the page itself marked "from the writer's
memory; details unverified". Neither was in any source on this branch. L004
has since confirmed both (alert C17), and they are cited as KL08.

Disagreements the page now carries: next-symbol against past–future
predictability in the relay; the relay audit's own headline against its
frozen-history control; concavity (K32) against the two simulated viability
curves (C3).

## Q3.2

Corrections:

1. "Residents' predictive information rises only against a signal their own
   activity has degraded (0.531 to 0.325)." As Q3.1 item 1: degraded for the
   next symbol; past–future information first rises from 0.5310 to 0.8920.
2. "At 0.50 the winners store two or three symbols and read nothing." P12,
   as corrected: the winner changes between 0.05 and 0.10 per reading at
   supply 320 and between 0.10 and 0.15 at supply 5,000; a stored symbol
   costs 1.
3. K24, K25 and AP1 sat under "Established". They are P18, P12 and P09,
   candidates. Moved, with P18's two caveats from `principles.md` (the
   independent-history arm also changes overall predictability; the
   side-by-side reading is the inventory's).
4. "The depletion profile holds 0.47 to 0.77 bits about the substrate 160
   time units later (feed level alone: at most 0.085)" was stated as
   established. I001 review, alternative explanation 3 and objection 6: this
   is persistence of a slow field (0.77 is the value under the constant
   drive, where nothing happens), the feed level is not the relevant
   baseline, and it does not show that activity leaves a forecast of the
   remaining supply. Moved to section 3 with the review's reading.
5. "The record is specific to past presence for about 320 time units." The
   review's supported wording adds the size: 0.06 to 0.25 bits, and under
   the Markov drive about half the report's figure once feed history is
   conditioned on. Added.
6. Table of three changes: predictability "rises in M01's substrate (P08)".
   No source measures a change in predictability with consumers in M01.
   Replaced by "not measured as a change".
7. Section 3: "It falls in the archive's hand-built models and rises from
   near zero in M01." Replaced: in the relay the direction depends on the
   measure (item 1), and M01's number is field persistence (item 4).
8. Table of three changes: "falls in the relay and trace models (K22, K23)".
   The trace model's figures are P17's (residents hold 0.001 to 0.02 bits
   against 0.531), a candidate.
9. K21: "two designed optical devices"; "a passive element gives the same
   downstream effect"; "derived, independently checked". K21: two
   calculations in one family; the passive attenuator reproduces the second
   calculation's downstream effect; derived with bounds, independently
   audited, reviewed.
10. P08 row: "simulated, independently checked". I001: independently
    reviewed, with the claim narrowed.
11. `still2009-interactive`: "which distinctions about the past are worth
    keeping depends on its policy". The paper's statement is that the
    optimal partition of histories depends on the policy; "worth keeping" is
    the note's reading. Reworded to the paper's statement.
12. Cremer et al.: the review's verdict is now X15; the joint review's
    remark (inventory A01.9) has no ledger entry and is marked unverified.
13. Open item 3: "memory minus prediction is not a dissipation (C12)". In
    the alert that is "our reading", and worded "should not be read as".
14. Section 6 now names what the check found the question must respect:
    report more than one measure of the environment (K22, X10), and
    condition on feed history and separate field persistence (I001 review).

Removed: nothing.

Disagreements the page now carries: the I001 report against its review on
the forward-looking figure; the two measures of predictability in the
relay; D004 and N001 (the record as evidence) against P18 (access to the
evidence makes more memory pay less); the archive memo on Cremer et al.
against its review.

## Q3.3

Corrections:

1. K14: "independently checked". K14 and VERIFICATION: downgraded. The
   fixed-supply control is the reviewer's own exact calculation and nobody
   else checked it; the constant matches the reference case at a fraction of
   one half only.
2. K19 and AX5 sat under "Established". They are P15 and X14. Moved to
   candidates.
3. K16: "a surplus helps establish a better forecast once ... derived,
   independently checked". K16: 8.43% to 20.84%; a donor restores 20.84%
   exactly; the gap shrinks to 0.14 or 0.25 points with a longer trial or a
   larger reserve; derived, simulated, independently audited, reviewed by
   the archive's coordinator. Numbers and strength added.
4. K10 against K14 was a dispute ("the archive proposes"). K14 is now a
   known result and K10 carries its condition. Restated as a narrowing.
5. K10: conditions said only "private, vertically inherited returns". The
   manuscript's Theorem 4 compares inherited allocation variants in a seeded
   clonal model, so heredity is assumed. Added.
6. K09: "designed device; no heredity". The manuscript's Theorem 3 is a
   within-lineage constitutive law with a seed, not a device; K09's ledger
   conditions call it a seeded, deterministic limit and K15 shows the finite
   device is without a predictive slot 85.45% of the time at a fraction of
   0.30. Restated, with K15 added.
7. "P04; K20: ... Capacity rises while the community captures less ...
   rungs supplied by hand; partly derived, simulated." K20 is the
   host–parasite half only: derived by an independent reviewer and checked
   against 102 runs; benefits are assigned by capacity and no predictor is
   run. "Rungs supplied" describes the partner model (P15, P16). Split.
8. X04: "the archive finds depth 5 (INVENTORY M5.4)". X04 as amended states
   this itself. Added VERIFICATION note 11: the archive's original sweep
   shows 2.00 and 2.74 without eavesdroppers when depth is the deepest class
   present, so "stays at depth one" depends on the measure. The ledger is
   unchanged.
9. Open, "Removing reinvestment ... Not shown: removal of reinvestment,
   with variation held fixed, in a model whose reinvestment rule is not
   written in predictive bits; any such test without agents." Not open as
   stated. K16 is that test for one change: the receiver has one device, no
   agents or heredity, the edit rule is the same in both histories, and the
   information score is outside the dynamics. K18 gives the second change (a
   net loss of 4.04 points). What remains open is the test over a sequence
   in which exploitation alters the next opportunity, and in a
   self-organised system.
10. Open, "Saturation ... Not shown: any model, with or without agents".
    L001's statement is for systems with no designed agent. Scoped.
11. "Prediction finances prediction against AP2": AP2 is P10, a candidate;
    the known result behind it is K16. Restated.
12. "Nobody has put them in one model" (K10 and KL03). Reworded to what the
    sources support: no source here does.
13. Section 6 now names K15 (the law is a seeded limit), K14's fixed-supply
    control and X11 (a dependence of the ceiling on activity must not be
    placed by rule).

Removed: nothing.

Disagreements the page now carries: K10's optimum against K14's
fixed-supply control; the reinvestment-removal test against X14; X04's
"depth one" against the original sweep's measure; K10 against KL03 on what
"private returns" covers.

## Q4.1

Corrections:

1. "In two arms-race models the greatest capacity rises while the simplest
   types persist, the mean falls (5 to 12, 2.67 to 1.05) and less external
   supply is captured (K20)." K20 is the host–parasite model, where mean
   capacity rises with supply (37.0 at the largest) and the hosts' capture
   falls (160.92 against 168.92). The falling mean, the persisting simplest
   types and the figures quoted belong to the partner model, P16, an
   unreviewed candidate. Split.
2. K19 sat under "Established". It is P15. Moved.
3. P01 to P03: "two independent solutions". Three.
4. P02: verification found that inside a pooled block the block's mean
   return sits at break-even, not each source's. Noted; the ledger is
   unchanged.
5. P03 against the partner model: confirmed, and scoped. See below.
6. "In K22 the best resident's score rises while the environment's
   predictability falls." Next-symbol predictability; past–future
   information first rises.
7. K34: "derived, simulated check". K34(b) has the author's simulated check
   and is not confirmed by the independent audit.
8. K18: "derived, simulated, independently checked". Also reviewed by the
   archive's coordinator; holds among the 20.06% of starts with two inputs
   and enough reserve.
9. "Living pairs lose more components than they buy, so the rise is
   selection and copying (archive correction to K07, K08)." K07 and
   VERIFICATION: the counts are components, not predictive bits, the
   simulation is unreviewed, and the negative within-lineage term is the
   inventory's inference.
10. Open: "the one ablation that keeps variation (K19)". There is a second,
    for a single change: the receiver's disconnection control (K12, K16:
    50.01% to 20.85%), in a model whose rules do not refer to bits.
11. Open: "No frontier result is scored as predictive information on a
    common task, or as extent." Not open as stated. The relay is scored on a
    common task (K22), the trace model likewise (P17, candidate), and P19
    reports extent per bit for the largest surviving record. What is open is
    any such score for a sequence that was not prescribed.
12. Open: "No asymmetry between losing and gaining has been measured."
    K18 measures one, in the direction that erodes retention. Restated.
13. Model table: "Archive arms races (K19, K20)" described the partner
    model only. Split into the host–parasite model (K20) and the partner
    model (P15, P16).
14. Host depth: "probably different statistics" was the page's guess.
    Replaced by what the sources show: the README does not name its
    statistic.
15. "Counting capacity as predictive information failed in three models
    (AX8)." X17: three cases, the third from an unreviewed model (P12).

Removed, then restored at the level of its abstract after L005: the
suggestion to read McShea (1994). It was in no source on this branch.

**P03.** The page reported that P03 fails in the partner model. Confirmed
with a narrower wording. Inventory M5.12 and the archive writeup
(`predictive_frontier.pdf`, "why the simplest types persist") prove that
every class from zero to twelve bits stays bounded away from zero, for the
matched system at the reference supply and payoffs with no conversions,
losses of components, switching or mutation; arrival from a one-bit
population is a separate numerical result (zero-bit pairs above the cutoff
in 99.6% of late samples, M5.1). That model has no nested sources, so this
is a limit on P03's scope, not a counterexample inside its own model.
`principles.md` already says so.

## Q4.2

Corrections:

1. K26: "the advantage vanishes if the question is announced before the
   record is written". K26: both worlds then give the same catch
   probabilities. Reworded; strength now "not audited or reviewed".
2. K27: "extent times the bits each target needs is at most capacity plus
   the targets' total correlation". That form is inventory M7.2. K27 states
   the bound on summed information. Ledger wording used.
3. K28 sat under "Established". It is P19. Moved, with its reach figures.
4. AP5 is P13, a candidate. Stated as one.
5. "Reach in space and prediction in time are then one quantity" (P07 row).
   That is a hint in I001's assessment, not a finding. Moved to section 3.
6. "P07 is the only result here in a self-organised system." The page's own
   table lists Rivoire and Bunin's carry-over, which is physics-alone.
   Changed to "our only result".
7. Open: "No derivation or model shows reach increasing under any
   dynamics." P19 gives different reach at different prescribed supplies, a
   comparison between equilibria. Added.
8. Open: K26 "has no sensing cost and no noise". Added that the note's own
   proposed test was not run (P13).
9. Section 6: added X18 (information summed over targets is not a work
   budget), which the question's "stored information per target" must
   respect.
10. Still, Crutchfield and Ellison (2010): "appears to connect the
    bottleneck to causal states". `leads.md`: the passive case, in which the
    predictive bottleneck recovers causal states; not opened.

Removed: the suggestion to read Creutzig, Globerson and Tishby (2009). It
is in no source here.

## Q5

Corrections:

1. K01: "survives, while the environment takes no feedback". K01 also
   requires no shared noise. Added.
2. K34: "derived". K34(c) is derived and is not confirmed by the
   independent audit. Conditions added: access prescribed, heritable types,
   nothing in the model is prediction.
3. K30 and K33: one strength for both. K30 is not audited or reviewed; K33
   is independently audited and reviewed. Separated.
4. "X02; K28 adds an instance." K28 is P19, a candidate; X02 records three
   models.
5. "P04; K19." K19 is P15, a candidate. Added that an opacity-type ceiling
   is derived for the host–parasite model (K20).
6. "M7.16 and M7.17 (derived)". The inventory marks M7.16 derived and M7.17
   recorded. Neither has a ledger entry.
7. K01 and K02 dispute: added the review's shared-cause case, as Q3.1
   item 9.
8. "K28: entry is blocked at cue fidelity 0.90." P19, a candidate.
9. "The manuscript's loop gains at one temperature only because each slot
   has an external work account." K11: every slot is given a fixed external
   work account, so the saving is a smaller loss out of a supply provided
   from outside, at mean power. "Gains" removed.
10. Model table: "a lineage population for K09". The manuscript's Theorem 3
    is a within-lineage law with no population (the population results are
    K07, K08 and K10). This also disagreed with the drafted Q3.3. Corrected
    on both pages.
11. Model table: K28 is P19; K20 added to the legacy row.
12. P07 and P08: labelled candidates; "simulated" became "simulated,
    independently reviewed".

Removed: the suggestion to read Massey (1990), with the statement that it is
"the usual starting point" for feedback information measures. It is in no
source here.

## Q6.2

Corrections:

1. K33: flags removed; strength (derived, independently audited, reviewed)
   and two conditions from the ledger added (exact up to 0.843 bits, an
   upper bound above; costs not included).
2. Cremer et al. row: the review's verdict is now X15; the inventory items
   behind it are marked unverified.
3. Endres preprints were cited as a source for a claim. `leads.md` says
   nothing in it should be cited as a source. Restated as a lead.
4. "Inventory A01.7 to A01.9 ... not proposed for a ledger." The review's
   verdict was entered as X15.
5. KL05: added its condition from the ledger (positively correlated
   environments only).
6. Section 6: added X15 (speed is not captured work).
7. Tagkopoulos, Liu and Tavazoie (2008): "not in the sources". It is in
   `leads.md`, from another paper's reference list, not opened.

Removed: the title and the description of Tagkopoulos et al. ("bears on
anticipatory regulation in E. coli"), which came from memory.

Disagreement the page carries: `map.md` and the L001 report cite Reid et al.
2012 as read through a tool's account, while `leads.md` (L002) lists the same
reference as not looked up. The page already said so; confirmed.

## Items that were "Open" and are not, or "Established" and are not

- Q3.3, removal of reinvestment with variation fixed and no rule in bits:
  done once, for one change, by K16. See Q3.3 item 9.
- Q4.1, no frontier scored on a common task or as extent: done for
  prescribed sequences by K22, P17 and P19. See Q4.1 item 11.
- Q4.1, the only ablation of forecasting that keeps variation: there is a
  second (K12, K16). The same sentence stands in `Q0.2.md`, outside this
  check.
- Q3.2, the forward-looking record in M01: not established. See Q3.2
  item 4.
- Q4.1, "the mean falls" in two arms-race models: established in neither as
  a known result; a candidate in one. See Q4.1 item 1.
- Results moved from "Established" to candidates: P12, P15, P16, P17, P18,
  P19, and the general statements P09, P10, P11, P13.

## Model assumptions in the section 3 pages

Checked against the inventory's "Which models prescribe their
opportunities" and each ledger entry's conditions. As the pages now stand:
nested ladder, prescribed, heritable types and selection; relay, written by
residents under an assigned rule, heritable types introduced by hand, income
equals the score; trace model, ages derived from transport and everything
else prescribed, heritable types, income equals the score; reach ladder,
grading derived and rewards prescribed, heritable types for the community
results; partner model, identical steps supplied without limit, agents and
heredity; host–parasite model, benefits assigned by capacity, agents and
heredity; receiver, optics, manuscript device, single designed devices with
no heredity or selection; M01, no sequence, no agents, heredity or
selection. K10 assumes heredity; K09 does not.

## Could not be checked

- Statements that rest on the reference guide's "use" and "check" lines
  were compared with `bibliography.md`, which paraphrases the guide. The
  guide's PDF was not opened.
- Published papers were not opened. Literature statements were checked
  against the notes, alerts and reports only.
- Archive numbers were checked against the ledgers, `INVENTORY.md` and
  `VERIFICATION.md`, and against the archive's files only at the three
  places listed at the top.
- July-manuscript entries other than K09 and K10 were checked against
  `known-results.md` only.

## After the check: literature request L004 folded in

L004 finished while this check was running. Its files are on `main` (commit
2713aa8) and not on this branch. They were read there, read-only: alerts A8
to A10 and C15 to C19, the L004 report, the note on Cremer et al., known
results KL01 (reworded) and KL07 to KL11, and decision D015. The pages cite
them by ID; nothing was copied. Until this branch is merged with `main`,
those IDs do not resolve in this branch's own ledgers.

| Page | What changed |
| --- | --- |
| Q3.1 | Added KL08 (by-products open niches with no information; resource list, by-product matrix and species pool prescribed) as a baseline, and KL10. The open item now says that a sequence of opportunities without forecasts is known, and that one demanding ever more prediction is known only where the target is another predictor. KL11 added as the reconciliation of linear, concave and threshold shapes; the unconfirmed non-convex frontier (C18) carried as unresolved. C18 added to the open item on routes between optima. Two rows added to the model table: cross-feeding models, and bit-guessers and parasites. |
| Q3.2 | Added KL09 as a measured result. The paragraph on Cremer et al. now carries the unresolved disagreement between X15 (no zero-information baseline; the mutant keeps other sensors) and L004 (the receptor mutant is a baseline for expansion and population size, not in bits, not at matched cost, not for work). L004's reading that the record is used at once, at the moving edge only, set against D004 and N001. KL08 added to open item 1; KL10 to the table of three changes. Open item 2 restated under D015 and KL07. New open item 5 on a second regularity, with L005 pending. |
| Q3.3 | Added KL10. The saturation paragraph no longer says that no model rises without bound: that holds for physics-alone models (C7); under heredity and a prescribed game memory size escalates to the model's limit, as loss avoidance with unlimited supply, and predictive information is not reported. KL01 row reworded with KL07 (no net gain at one temperature; a fuel and a load). KL03's condition narrowed to "no cost that rises with memory duration" (C19). KL09 noted under private against shared returns. Section 6 constrained by KL07, D015 and KL10. |
| Q4.1 | KL10 added as a row and to the first open item. |
| Q4.2 | One clause: no net gain at one temperature under chemical driving (KL07, D015). |
| Q5 | KL07 added as a power ceiling, with what it does not cover. D015 and C18 added to section 3. KL10 noted beside P04. KL07 added to the constraints of section 6. Ehrich and Sivak 2023 is no longer "read in part". |
| Q6.2 | Cremer et al. and Tweedy et al. rows now rest on L004's main-text reads; the two readings of the mutant control are carried as unresolved. Mitchell et al. 2009 is "abstract only, through a tool's account"; Tagkopoulos et al. 2008 added as a row on the same basis. The open item on a second regularity restated. A note that L005 is checking this leaf's citations and that the page needs another pass when it reports. |

Effects on the earlier log:

- **Q3.1, the removal of Goldford et al. and Marsland et al. is reversed.**
  L004 confirmed both citations (alert C17) and they now enter as KL08. The
  page's count is 14 corrected, none removed.
- **Q6.2, Tagkopoulos et al.** The description removed as coming from
  memory is replaced by what L004's tool account reports.
- **Decision D015 applied.** The seven pages were searched for statements
  that a subsystem gains by predicting. Three were reworded or qualified:
  the KL01 row of Q3.3, open item 2 of Q3.2, and the power rows and section
  3 of Q5. Elsewhere "gain" refers to a designed two-temperature engine, a
  designed device's surplus, or a catch probability, and was left.

Two small disagreements now on the pages and not resolved by any source:

- Cremer et al., unguided speed: L004 reads 0.62 mm per hour without the
  attractant (0.59 predicted); the archive memo gave about 0.9 for unguided
  fronts and 0.62 for a separate baseline (inventory A01.7, unverified).
- KL10 against K20 and P09: all three are loss avoidance, but KL10 has
  unlimited supply and K20 and P09 a fixed one, so "capture falls as
  capacity rises" is not shown for KL10.

Not checked for this addition: L004's notes other than the one on Cremer et
al.; the papers themselves.

## After the check: literature request L005 folded in

L005 finished after L004 and is on `main` (commit 069cf56). Read there,
read-only: alerts C20 to C26, the L005 report, and its notes on the leaf 4.1,
4.2 and 6.2 works. The report calls the alerts C15 to C21; the pages use the
numbers in `alerts.md`. Reading levels without an alert are cited as "L005
report, statement N". Nothing was copied.

| Page | What changed |
| --- | --- |
| Q6.2 | The sentence that none of the seven citations had been read in full is replaced: five have full main-text reads (Mattingly et al. 2021 and 2026, Ni et al. 2020, López García de Lomana et al. 2017, Mahilkar et al. 2022); Woelfle et al. 2004 and Mitchell et al. 2009 are abstract only and marked provisional. Each row now carries L005's statement and reading level. The square root moved from "unverified" to "right in form" with C23's conditions: a derived bound; speed measured linear in steepness over 0.1 to 0.4 per mm; information rate computed, not measured per gradient; cells at 65 ± 5% of the bound; not a measured shape for an access curve; speed, not power. C26 added: laboratory-evolved anticipation was often transient. The guide's "check" lines are replaced by L005's stated limits. |
| Q6.2, section 6 | The drafted question (is the Mattingly relation a square root, at a fixed environment?) is answered by L005 and was no longer open. Replaced by the reading question that remains: whether Mitchell et al. 2009 or Tagkopoulos et al. 2008, in full text, test the effect of one learned regularity on a second. Neither text was reached by L004 or L005. |
| Q4.1 | Roberts 2013 is no longer "indexed, not read": introduction and theorems through a tool's account, with the condition that its model has unlimited growth and no cost of position, so it is a warning and not the matched null. Knoll and Bambach 2000: abstract only, stated as such. C26 added to the open item on reversal. Section 6 no longer proposes reading Roberts first. |
| Q4.1, McShea 1994 | The removal recorded above is reversed. L005 read the abstract: three tests separating driven from passive trends, none of them on a maximum. Cited at that level in section 6. The page's count is now 15 corrected, none removed. |
| Q4.2 | Shalizi and Crutchfield 2001 (main text through a tool's account), Still, Crutchfield and Ellison 2010 (first part through a tool's account) and Bialek et al. 2001 (about one third through a tool's account) are now rows with what each supports. None supports reach: L005's reading is that none of the papers sharing the bottleneck objective says how many futures one record serves. Creutzig et al. 2009 was sought and not reached; the earlier removal stands, with that noted. Tishby et al. 1999 and Kawan 2018 were not opened. |
| Q5 | C24 added beside X06 (holding costs exist for stated implementations; none universal). Tzelios and Bishop 2021 changed from "abstract only ... bounded by" to L005's partial read: a numerical trend, not a proved bound. |

Reading levels through "a tool's account" mean a fetch tool's answer about
the page, not the page: L005 says equations and numbers from those reads
should be checked before reuse. The pages carry that label on each row.

Not checked for this addition: the papers themselves; L005's notes on works
outside leaves 4.1, 4.2 and 6.2.

## Length

All seven pages are over the 1,000-word aim: about 1,400 to 1,600 words of
text after L004 and L005, against 1,030 to 1,130 as drafted. The corrections added
conditions, strengths and a second measure where one stood before, L004
added five known results, and sourced content was not dropped. The three
section 3 pages are the longest. They could be shortened by moving the model
tables to one shared page.

## Not changed, for the next assessment

- `knowledge/README.md` still lists these seven leaves as "not yet checked".
- Alert IDs A8 to A10 and C15 to C26, and KL07 to KL11, resolve only on
  `main`. This branch should be merged with `main` before the pages are
  read against the ledgers.
- P02 and X04 carry the two verification findings above only on the pages;
  the ledgers are unchanged.
- K01's ledger conditions name shared noise; the pages that quote K01 as
  "no feedback" alone (outside this check) may need the same addition.
