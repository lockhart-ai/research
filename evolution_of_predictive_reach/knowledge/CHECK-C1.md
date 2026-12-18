# Check C1: leaves 0.1 to 2.2 against their sources

Done 18 December 2026 by a checker who did not draft the pages. Pages:
`Q0.1.md`, `Q0.2.md`, `Q1.1.md`, `Q1.2.md`, `Q1.3.md`, `Q1.4.md`, `Q2.1.md`,
`Q2.2.md`.

## How it was done

Every statement with an ID or a citation was compared with the ledger entry,
alert, note or report it names. Read for this: `log/known-results.md`,
`principles.md`, `dead-ends.md`, `decisions.md`, `proposals.md`; the I001
assessment and review, and the I001 report where a page quoted a number found
in neither; `literature/alerts.md`; the L002 and L003 reports; 27 notes;
`map.md` and `bibliography.md` for the entries cited; `VERIFICATION.md` in
full. Three statements were taken one level down, to the July manuscript's
PDF and to two archive files. The superseded programme editions were not
opened. No simulation was run and nothing outside `knowledge/` was edited.

Late in the check, literature requests L004 and L005 were merged to `main`.
Their results were read there and folded in by ID: alerts A8 to A10 and C15
to C26, both reports, KL01 as reworded, KL07 to KL11 and decision D015.
Their files are not on this branch. See "After L004" and "After L005".

"Corrected" means the page's wording was changed because it differed from
its source. Replacing a provisional ID by its final one is not counted
unless the statement changed too.

| Page | Statements in the draft | Corrected | Removed | Added | Rewritten after L004, L005 |
| --- | ---: | ---: | ---: | ---: | ---: |
| Q0.1 | 30 | 11 | 1 | 1 | 5 |
| Q0.2 | 30 | 10 | 1 | 3 | 1 |
| Q1.1 | 28 | 9 | 2 | 2 | 6 |
| Q1.2 | 30 | 8 | 0 | 1 | 7 |
| Q1.3 | 32 | 10 | 0 | 0 | 8 |
| Q1.4 | 32 | 9 | 2 | 2 | 5 |
| Q2.1 | 25 | 8 | 0 | 0 | 6 |
| Q2.2 | 26 | 8 | 0 | 1 | 5 |

## Changes common to all pages

- Provisional IDs replaced: K19 is P15; the partner half of K20 is P16; K23
  is P17; K24 is P18; K25 and AP4 are P12; K28 is P19; AP1 to AP6 are P09 to
  P14; AX1 to AX9 are X10 to X18. "(archive, proposed, verification pending)"
  and the `[A]` mark are gone.
- A result that is now a candidate principle is stated as a candidate, with
  "unreviewed" and the number of models, and sits under "Disputed or
  uncertain" or "Our own work", not under "Established".
- Strength of evidence for archive entries uses the ledger's words (derived,
  simulated, independently audited, reviewed). "Independently checked" was
  the drafts' word for K14, K15 and K16 to K18; the ledger says K14 and K15
  are the manuscript reviewer's own calculation, checked by nobody else.
- Alert numbers were already the merged ones (A7, C10 to C14) on every page.
- Each page keeps its six numbered sections. The drafts' unnumbered "Needs
  reading" list is kept after section 6, shortened.

## Q0.1

Corrections.

1. Row 1. Said: one set of conditions for K01 and K02, strength
   "independently checked". Ledger: K01 needs no feedback and no shared
   noise; K02 adds the Markov environment. The I001 review reports the bound
   held under its six variations.
2. Row 5. Said: four rules that can be fixed in advance, including local
   transfer entropy, "all four works not read in full". `map.md`'s bearing
   lists three; it reports local transfer entropy as identifying carriers of
   transfer in cellular automata, not as a subsystem rule. Froese et al. was
   read in part. The fourth rule is removed.
3. Row 6. Said: "semantic information can be measured by an intervention
   family". Notes: both studies measure a transfer entropy at the degraded
   channel, and Sowinski et al. state the full Kolchinsky-Wolpert construction
   was not attempted.
4. Row 7. Said: estimator bias "0.04 to 0.09 in share, depending on how the
   information is spread". Review: unbiased when spread over the four
   coordinates, low by 0.04 to 0.09 when one coordinate carries it.
5. Row 8. Said: "one pre-registered comparison reversed on identical rows".
   Review: E4c was a row-set effect and is "equal on identical rows".
6. Section 3, first bullet. Said: "the programme excludes this". Alert C5:
   the programme's rule is stricter than the framework and should say so.
7. K22. Said: the best subsystem's score rose "while the environment's
   predictability fell by more". Ledger (corrected on verification): the
   score rose from 0.0405 to 0.3131 bits; next-symbol predictability fell
   from 0.5310 to 0.3247, which is less; past-future information is above its
   starting value at every stage.
8. K25 and AX8. Said: a measure of internal state alone "scored a winning
   reader as a loss". P12: it "would have scored" it so; one unreviewed
   model. Now a candidate.
9. Open. Said: no transfer entropy "exists for any model". The sources hold
   transfer entropy for designed agents (row 6); it is unmeasured in M01.
10. Open. Said: no two rules have been compared on the same runs. The I001
    review varied the threshold of one rule (0.03 and 0.5). What is open is a
    comparison of two kinds of rule.
11. Section 6. Said: test the estimator on K29 "at I001's sample sizes and
    class balances". K29 as entered has one flip rate for the drive, so its
    cases are balanced; the unbalanced cases need another known-answer case.

Added: the K22 bullet under "Disputed", carrying the two measures of the
environment (K22, X10).

## Q0.2

Corrections.

1. K01, K02 row. Said: "explanation of one limit". No source scores the
   bound against the explanation standard; the I001 assessment claims
   existence.
2. P07 row. Said: "existence; explanation in part". Ledger: standard met is
   existence; "partly" is in the derived column.
3. Archive row. Cited `PROPOSED-LEDGER.md`'s preamble. Now cites the ledger
   headers, and names the models in which income equals an information
   score (relay, trace, priced ladder).
4. Rivoire and Bunin row. Scope said "physics alone". The sources say no
   learner or replicator is designed in, and L002 lists what is set by hand.
5. Section 3, "what counts as a second model". Said: the archive offers its
   trace model as a second implementation of P08. Verification refused it
   (the record is deposited by rule) and refused the partner model for P04
   and P14. Moved to the method list as settled.
6. Open. Said: beyond K01, "the only predictions on record made before the
   results were seen" are the theory note's for P07. The I001 review counts
   as real tests E4c, E5b, E5c, E6b and the theory note's ratios.
7. Open, decisive test. Cited K19 as a result. It is candidate P15:
   unreviewed, the comparison is the inventory's reading, and it exists only
   in preliminary variants.
8. K15. Strength now as the ledger gives it.
9. KL01. "Derived" was unqualified; the bound read by L003 is for thermal
   baths. Rewritten again after L004 (below).
10. K11 row. Added the mean-power level, the fixed external work account and
    the three points its reviewer left open, all from the ledger.

Removed: "their controls are the strongest prior art on function" (Needs
reading). L002 says the controls are stronger than L001 recorded; no source
ranks them.

Added from the ledger changes: K12's two further templates; the fixed-supply
and matched-transfer controls (K14, K16); what the archive's strength words
mean.

## Q1.1

Corrections.

1. Item 2. Conditions lacked "no interaction energy at the endpoints" (K31a).
   K31 is recorded as stated by the archive notes and not yet checked against
   the literature; the page now says so, and adds that summing the bound over
   uses of one record counts one resource repeatedly (K31, X18).
2. Item 3. "The fuel sets the energy scale" was given as part of K31b. It is
   programme text, not in the ledger entry. Removed from the row.
3. Item 6 and section 3. Said: that the two bounds give the whole curve "is
   the inventory's reading". Ledger: exact up to 0.843 bits, an upper bound
   above; the archive's log supports it. The caveat is removed.
4. Section 3, sign. Said all three works were read as abstracts. Gold and
   England 2019 was read further. Rewritten again after L005.
5. Open. "Has been measured anywhere" now reads "no source reports".
6. Open, competitors. K21 gives two marginal values behind an upstream user,
   so what is missing is a curve, not any result at all.
7. Open, three gaps. Said: not separated in any model. K33 marks two limits
   in one designed engine. Open for self-organised models.
8. Open. Said: "every derived curve above is gross". Items 2 and 4 include
   the bound cost of kT per stored nat (L003, Part A.3).
9. Section 6. The "under 4%" figure was attributed to alert C14; it is in the
   note and the L003 report.

Added: K21 under own work; "capacity is not the argument" under disputed
(K32, X17), which replaces the draft's AX8 bullet.

## Q1.2

Corrections.

1. Item 6. Said: "nothing beyond knowledge of the present can be held about
   the future". Review's wording: memory of anything earlier adds nothing
   beyond what it contributes to knowing the present.
2. K30. Lacked the verified correction: a matched coupling at one site pays
   from the start at 22 of 32 sites. Strength split into derived and the
   author's simulation.
3. Section 4, K16. Said, citing K16: any preset passive split writes the
   better setting with probability at most 14.30%. The ledger entry does not
   contain this and A003 did not verify it. It is in the receiver's memo
   (found there in this check) and in inventory item A03.4. Kept, marked as
   not in the ledgers.
4. Open. Said: no bound over all rivals with less information exists. K33
   bounds gross work at each information level for one engine and K31b
   bounds a fixed payoff. Open: any self-organised system, any account net of
   costs, and the rivals the leaf names.
5. Open. Said: no derivation turns a duration into a return. K30 (a mode pays
   exactly when 2λτ < ln(T_hot/T_cold)) and K33 (0.42 persistence times) do,
   for designed devices.
6. Open. Said: "no model has a record that costs something and is ablated at
   fixed cost". K12 and the disconnection test in the receiver of K16 (50.01%
   to 20.85%) are such ablations in designed devices. Open for self-organised
   models only.
7. Section 3, the programme's first case. Added K31a with its conditions.
8. X03. Added the ledger's point that the model does not fix the cost of
   hiding.

Added: K31b beside K33 in the table. Moved: the controller-cost result
(Ehrich, Still and Sivak 2023) now sits in `Q1.3.md`, "Using", in full.

## Q1.3

Corrections.

1. K04 row. Said: "rederived in another framework". The note on Garner 2021:
   the same expression for a device the author calls neither a special case
   nor a generalisation of the 2012 system. Condition "no feedback" added.
   The L003 report calls it "recovered as a special case"; the page follows
   the note.
2. K05 row. Conditions now as the ledger: no change in harvesting, residual
   loss or operating cost.
3. Still 2020, R3. "A cycle dissipates at least kT per irrelevant nat" holds
   at a single temperature.
4. Govern and ten Wolde. Condition said "a constant concentration". Note:
   time-varying signals are not treated.
5. Holding. Said: a stability barrier "is not a universal bound on bits".
   X06: not a bound on bits per atom and no maintenance price; the archive's
   51.8 kT is a barrier height.
6. K25, AP4. Said: at 0.50 per sample internal memory won. Corrected on
   verification: the winner changes between 0.05 and 0.10 per sample at
   supply 320 and between 0.10 and 0.15 at 5,000, against 1 per stored
   symbol. Now candidate P12, moved from "our own work" to "disputed".
7. P05's open issue. Now in the ledger's words.
8. Open. Said: C(I) "has not been computed as a curve for any
   implementation". Not in any source read in full; the map names Tjalma et
   al. 2023 (abstract only) as the closest.
9. Open. The clock "is unpriced". Qualified: a lower bound exists for a
   controller's update, with an external schedule kept.
10. Open. Said: nothing found on cost against range of forecasts. K26 gives
    bits needed against the number of horizons, with a free sensor.

## Q1.4

Corrections.

1. K09 against K15. The draft ran the two halves of K15 together. They are
   at reinvestment fractions 0.30 and 0.50. Moved to "Established" with the
   ledger's strength.
2. K10. Said: "finite network gives 0.504 against 0.5 (simulated)". Ledger:
   0.50409; and the optimum needs a supply that grows with the predictor
   (K14), now a condition.
3. K11. Strength said "simulated at mean power". Ledger: the manuscript's
   construction, reference case reproduced by its reviewer, three points
   left open.
4. P05 as a criterion. Said: "a repaying change could be unaffordable at
   commitment" and that P05 is "neither necessary nor sufficient".
   Verification found the first not shown (the receiver's change does not
   repay within its window) and replaced it. Both statements removed.
5. K16 to K18. Moved to "Established" with conditions; AX4 is X13; the
   general statements are candidates P10 and P11.
6. P02. Added `VERIFICATION.md` note 10: exact only where supplies strictly
   decrease. The ledger entry is unchanged, so the page carries both.
7. Section 4. "Replacement without expansion" was a gloss with no source.
   Removed.
8. Open. "Has no definition in any model" shortened to what K09 supports:
   eta is imposed.
9. Section 6. Added that K30 excludes clock, barrier and construction costs.

Added: the open question left by the review behind K18; candidate P10.

## Q2.1

Corrections.

1. I001 row. The numbers 0.241 bits and 91% are in the I001 report, not the
   assessment or review; cited there. Added the review's point that the
   substrate reading follows algebraically from the feed term.
2. Kondepudi, Froese row. "With no forecast" is our reading; the notes say
   no information measure was computed.
3. "Generic" bullet. Said: K01, KL06 and KL05 "together say" passive
   dynamics retain memory of the present. Each is now given what it says, and
   "the only physical instances" reads "the ledger names two".
4. C1 bullet. Reading levels corrected, then rewritten after L005.
5. A1. "Repeats its training drive" is "repeat or closely vary" in L002.
6. Open 1. Said: not computed, what a subsystem holds about the future of
   the altered environment. I001 computed what the depletion profile holds
   about the later substrate (0.47 to 0.77 bits), which the review reads as
   persistence of a slow field. Narrowed to pulses against passive medium.
7. Open 5. Added P08 and the refusal of the trace model as its second
   implementation.
8. Section 6. Added the slow-field baseline as a constraint.

IDs: K29 confirmed, with the ledger's conditions.

## Q2.2

Corrections.

1. K30, AP6 row. Said: "all 64 random starts lost work first", read as a
   first paying record needing a reserve. Corrected on verification: those
   starts were unmatched; a matched local coupling pays from the start at 22
   of 32 sites, by a small margin.
2. K15. As Q1.4, item 1.
3. P05 against K16 to K18. "Neither necessary nor sufficient" removed, as
   Q1.4, item 4.
4. K25. Now P12 with the corrected crossover.
5. KL01 row. Said: "a first paying record needs two sources". KL01 says net
   gain needs them. Rewritten again after L004.
6. P08 row. "Outlasts the pulse that made it" is not in the source; now "a
   record specific to past occupation persists".
7. K16 strength. In the ledger's words.
8. Section 6. Added P18's caveat that the independent-record arm also
   changes overall predictability.

Moved out of "Established": K28 (now candidate P19); AP6 (now candidate
P14, one implementation, not supported by the partner model); and inventory
item M7.20, which has no ledger entry. M7.20 is kept under "Our own work" as
a pointer; it was found in the archive note in this check.

Added: the "does a first paying record need a reserve?" bullet.

## After L004

- **Q1.2.** The open item "KL01 has no proof in the sources for an
  isothermal, chemically driven system" and the derivation proposed in
  section 6 are overtaken by KL07 (alert A8) and removed. New table row for
  KL07. "The second source in M01 is unnamed" is replaced by what alert C15
  and D015 say: a fuel and a load; in M01 only free energy held in the
  structure. "Open" now lists what KL07 does not cover (space; a subsystem
  that is a pattern; information about a supply's future) and that no source
  defines the free energy held in a pulse (alert C16). Section 6 now asks
  for the least of these: KL07's chain with information about the next value
  of a time-varying fuel, for two well-mixed components. The X15 bullet now
  carries L004's different reading of the Cremer et al. control (KL09).
  Leighton et al. is recorded as read in full.
- **Q1.1.** "The shape" no longer reads as a list of conflicting reports:
  KL11 (alert C18) gives the three as nested objects. Kept: the concave
  envelope of the Sowinski curve is uncomputed, and Moffett and Eckford 2022
  was reached only through a summary, so the reported non-convex case is
  unconfirmed. Added: the optimum can jump and regress. Section 6 no longer
  says "a second source of fluctuations": it states the thermal case and the
  isothermal one (fuel and load, KL07) separately.
- **Q1.4.** Item 7 now gives both cases of KL01. A bullet under "Disputed"
  applies D015 to "return" and "surplus": these are quantities of designed
  devices; in M01 function can only mean that persistence depends on
  information. The first open item was "no source shows a self-organised
  subsystem retaining a return" and now asks for free energy held in a
  structure because of its information. KL03's condition follows alert C19.
- **Q0.1.** Row 4 and one open item: alert C16 (a definition exists for
  well-mixed networks with labelled double states) and D015.
- **Q0.2.** The method bullet on KL01 states D015 in full.
- **Q1.3.** KL03's condition and the Lee et al. bullet follow alert C19; the
  open item on the transferred term is narrowed by alert C16.
- **Q2.1, Q2.2.** D015 where "capture" or a "paying" record is mentioned;
  "second source" reworded. Q2.2 adds KL09 (a self-made cue is used at once
  at the front and is not a store).

## After L005

- **Q0.1.** New row for alert C25: the direction of the bias found in I001
  is the expected one, and no published correction covers the estimator in
  `lib/` near the ceiling. The draft's "not in the sources: any reference on
  estimator bias" is removed. Section 6 carries the alert's recommendation
  (calibrate on matched synthetic cases; subsample-drift and k-stability
  checks). All five works were reached through a tool's account, and the
  page says so.
- **Q1.3.** New "Holding" row for alert C24 (three implementation-specific
  results). The open item "no result in the sources" now reads "no universal
  result", with what none of the three covers. New bullet for alert C22: the
  programme's sentence on sensing rests on Lan et al. 2012, which is about
  sensory adaptation; Govern and ten Wolde 2014 is the source for precision,
  confirmed by L005 from the abstract only, with the page's two figures
  resting on L002's partial read. The learning-rate bullet now follows
  section 3 of the L005 report.
- **Q2.1.** The sign bullet follows alert C20: either sign, both in one of
  the cited papers, no general criterion, and the "more work" mechanism
  resting on an abstract. New bullet for alert C21 on England 2013. The
  acquisition row now gives what L005 read of Gold and England 2019 and
  Zhong et al. 2021. "Needs reading" is rewritten: the three programme
  references now have notes on `main`.
- **Q1.1.** The sign bullet points to alert C20. Alert C23 is added to "the
  measured curve is not the power curve".
- **Q1.2, Q2.2.** Alert C26. One correction made while folding it in: the
  alert's sentence on E. coli can be read as a loss; the L005 report says
  the response appeared in two of three lines by 600 generations, and the
  pages say that.

## Disagreements between sources that the pages now carry

- K22: next-symbol predictability against past-future information (Q0.1).
- P02 against `VERIFICATION.md` note 10 (Q1.4).
- K09's "persists" against K15's finite machine (Q1.4, Q2.2).
- P05 against K16 and K17 (Q1.4, Q2.2).
- K30: unmatched starts need a reserve, a matched coupling does not (Q2.2).
- The L003 report against the note on Garner 2021 (Q1.3).
- X15 against KL09 on the mutant control in Cremer et al. 2019 (Q1.2, Q1.1).
- Moffett and Eckford's reported non-convex case against the concavity of
  K32 and alert C13, unconfirmed (Q1.1).
- Barato et al. 2014 against Brittain et al. 2017 on what the learning rate
  measures (Q1.3).
- The sign of work absorption in matter adapted to a drive (Q2.1, Q1.1).
- L001 against L002 on Lee et al., on A1's ablation and on alert C2 (Q1.3,
  Q2.2, Q1.2), unchanged from the drafts.

## For whoever owns the ledgers

- Two archive findings are used by pages and have no ledger entry: the
  blind-split bound (inventory A03.4) and the establishment probability
  (inventory M7.20). Both are in the archive files as the inventory says.
- P02 and `VERIFICATION.md` note 10 await the next assessment.
- On `main`, KL01's source cell still gives Leighton et al. as "read in
  part" while KL07 gives it as read in full, and KL03 still says "no cost of
  memory" where alert C19 asks for "no cost that rises with memory duration".
- Alert C26's sentence on Mahilkar et al. 2022 is ambiguous as written (see
  "After L005").
- `knowledge/README.md` still lists these leaves as "not yet checked"; it was
  not to be edited in this task.

## Not checked

- Published papers: only notes, reports and alerts were read, as instructed.
- The notes written by L004 and L005: their alerts, reports and ledger
  entries were read; the notes themselves were not opened.
- `literature/leads.md` and `bibliography.md` beyond the entries cited.
- The archive's files, except the three passages named above.
- Length. The pages run from about 1,290 to 1,720 words against an aim of
  1,000. Verification moved K14 to K18 and K30 into "Established" with their
  conditions, and L004 and L005 added KL07, KL11, D015 and seven alerts.
  Cutting further would have dropped sourced content; splitting the long
  tables is a decision for the programme.
