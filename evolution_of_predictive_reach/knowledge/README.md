# State of knowledge

What is already known for each question in the programme, before new models
are built. This folder is filled during the groundwork phase (decision D012)
and kept current afterwards.

The ledgers in `log/` list results one by one. This folder arranges them by
question, so that for any leaf of the question tree one page shows what is
established, what is disputed and what is open.

## One file per leaf

`Q0.1.md`, `Q0.2.md`, `Q1.1.md`, ... `Q5.md`, `Q6.1.md`, ... Each has the same
sections:

1. **The question**, as the current programme states it.
2. **Established.** Results that bear on it, each with its ID or citation, its
   conditions, and its strength: derived, simulated, independently checked,
   measured in experiment, or argued.
3. **Disputed or uncertain.** Where sources disagree or a result is narrower
   than it is usually quoted.
4. **Our own work.** What the July manuscript, the legacy models, the archive
   and the iterations contribute, by ID.
5. **Open.** What nobody has shown, stated as specifically as possible.
6. **Smallest next question.** The least expensive thing that would move this
   leaf, and whether it needs a model, a derivation or more reading.

Nothing goes in a leaf file without a ledger entry, a literature note or a
citation behind it. A leaf file changes nothing in the programme.

## Sources to digest

The groundwork is finished when every source below is marked digested and
every leaf file has been reviewed.

| Source | Where | Feeds | Status |
| --- | --- | --- | --- |
| July 2026 manuscript | `legacy/july-2026-manuscript/` | K01 to K13 | Extracted. Being checked against Still's papers by L003. |
| Legacy models of 16 and 17 December | `legacy/` | P01 to P04, X01 to X06 | Extracted |
| Iteration I001 | `iterations/I001-acquisition-baseline/` | Leaves 2.1, 1.3, 3.2; P07, P08, X08, X09 | Assessed and merged |
| Archive: models, assignments, exploratory work | `legacy/archive-2026-12-17/INVENTORY.md`, `PROPOSED-LEDGER.md` | Proposed K14 to K34, candidate principles and dead ends, corrections to K09 to K11, K13, P01, P05 | Inventoried. Three headline numbers spot-checked. Independently verified (A003) and entered in the ledgers: see D014 and `VERIFICATION.md`. |
| Archive: superseded programme, differences only | `legacy/archive-2026-12-17/PROGRAMME-DIFFERENCES.md` | `log/proposals.md` | Compared: 71 differences, 6 conflicts, none adopted. Seven results without ledger entries passed to inventory A001. |
| Literature landscape | `literature/map.md`, `literature/alerts.md` | All leaves | First pass done, mostly from abstracts |
| Closest prior art, full reads | `literature/requests/L002-closest-prior-art/report.md` | Leaves 1.2, 1.3, 1.4, 2.2, 3.2, 3.3 | Done and merged. Two citations spot-checked. Not reached: Lindgren et al. 2004, the journal text of Rivoire and Bunin 2026, Liang 2022. |
| Still's results | `literature/requests/L003-still-results/report.md` | Leaves 1.2, 1.3, 1.4, 4.2; KL01, KL02, KL06 | Done and merged. All read as arXiv versions. K04, K11 and K12 corrected. |
| Works bearing on self-reinforcement and function | `literature/requests/L004-self-reinforcement-reads/report.md` | Leaves 1.1, 1.2, 1.4, 3.1, 3.2, 3.3; KL07 to KL11; D015 | Done and merged. Not reached: full texts of Mitchell 2009, Tagkopoulos 2008, Moffett and Eckford 2022. |
| The programme's own citations, checked | `literature/requests/L005-programme-citations/report.md` | Leaves 1.3, 2.1, 4.1, 4.2, 6.2; alerts C20 to C26; proposal N005 | Done and merged. 19 statements checked. Several works read only as abstracts or through a tool's account; the report says which. |
| Reference guide, 101 works | `literature/bibliography.md` | All leaves | Indexed by key with the leaf each bears on. 87 of the 101 had not been covered by the first literature pass. |

## Leaves

| Leaf | Question | File | Status |
| --- | --- | --- | --- |
| 0.1 | What is specified and what is measured? | `Q0.1.md` | Checked against sources (see `CHECK-C1.md`), with L004 and L005 folded in. |
| 0.2 | What standards must a result meet? | `Q0.2.md` | Checked against sources (see `CHECK-C1.md`), with L004 and L005 folded in. |
| 1.1 | How much of the supply is accessible with a given predictive capacity? | `Q1.1.md` | Checked against sources (see `CHECK-C1.md`), with L004 and L005 folded in. |
| 1.2 | When is a forecast physically necessary? | `Q1.2.md` | Checked against sources (see `CHECK-C1.md`), with L004 and L005 folded in. |
| 1.3 | What does predictive capacity cost? | `Q1.3.md` | Checked against sources (see `CHECK-C1.md`), with L004 and L005 folded in. |
| 1.4 | What can the return sustain? | `Q1.4.md` | Checked against sources (see `CHECK-C1.md`), with L004 and L005 folded in. |
| 2.1 | What can exist before a predictor? | `Q2.1.md` | Checked against sources (see `CHECK-C1.md`), with L004 and L005 folded in. |
| 2.2 | How is a first useful dependence established and retained? | `Q2.2.md` | Checked against sources (see `CHECK-C1.md`), with L004 and L005 folded in. |
| 3.1 | What could supply a sequence of opportunities? | `Q3.1.md` | Checked against sources (see `CHECK-C2.md`), with L004 and L005 folded in. |
| 3.2 | Can exploitation make prediction more valuable? | `Q3.2.md` | Checked against sources (see `CHECK-C2.md`), with L004 and L005 folded in. |
| 3.3 | When do the two effects reinforce each other? | `Q3.3.md` | Checked against sources (see `CHECK-C2.md`), with L004 and L005 folded in. |
| 4.1 | Why might the frontier move while most stay simple? | `Q4.1.md` | Checked against sources (see `CHECK-C2.md`), with L004 and L005 folded in. |
| 4.2 | Why might a general representation pay? | `Q4.2.md` | Checked against sources (see `CHECK-C2.md`), with L004 and L005 folded in. |
| 5 | Where does it stop? | `Q5.md` | Checked against sources (see `CHECK-C2.md`), with L004 and L005 folded in. |
| 6.2 | What has been measured in living systems? | `Q6.2.md` | Checked against sources (see `CHECK-C2.md`), with L004 and L005 folded in. |

After the leaves are filled, `gaps.md` in this folder ranks the open items
across all leaves, and that ranking decides what the next iterations are.
