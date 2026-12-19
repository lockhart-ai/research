# The evolution of predictive reach

**Start here: `programme/FUNDAMENTAL-QUESTION.md`.** It is the programme owner's own statement of what is to be shown and it governs every other file. Rule 10 below. How the work runs, who merges and how code is written: `WORKFLOW.md`. How to review: `REVIEWING.md`.

A research programme on one question, in the programme owner's words:

> Under what conditions does the dissipation of free energy give rise to the
> progressive accumulation of predictive information within localized
> physical structures?

The full statement is `programme/FUNDAMENTAL-QUESTION.md`. It is quoted and
never restated (rule 10).

The programme itself (how each part of that statement is pursued: question
tree, terms, standards, order of inquiry) is `programme/programme.md`. Everything else in this folder is the
record of working on it.

## Layout

```
evolution_of_predictive_reach/
  WORKFLOW.md       the working agreement: two pull requests per iteration, roles, code standards
  REVIEWING.md      how to review
  reproductions/    published models rebuilt, matched to their papers and probed (D022)
  programme/        where the research programme lives, and dated snapshots of it
  knowledge/        what is already known for each question, one file per leaf
  log/
    index.md        one line per iteration: ID, question, verdict
    known-results.md  what was established before these iterations began
    principles.md   candidate principles and their standing
    dead-ends.md    what failed and why
    decisions.md    changes to the programme or the method, and what prompted them
    proposals.md    ideas and candidate iterations awaiting assessment
  iterations/
    I001-short-name/
      brief.md        what the iteration was asked to do
      prereg.md       prediction, observable, ablation, what counts against
      runs/           configs, seeds, raw outputs
      analysis/       scripts that produce every figure and table
      report.md       result, candidate principle, attempted derivation
      review.md       independent reviewer's objections and their resolution
      assessment.md   verdict and what it changes
  models/           one folder per independent implementation, each with SPEC.md
  lib/              shared measurement code, with tests
  theory/           derivations, tied to principle IDs
  literature/       what is already known: map, prior-art alerts, notes, requests
  templates/        blank versions of every record
  legacy/           models built before the programme was fixed, and the archive of the earlier workstream
```

## IDs

| Thing | ID | Where |
| --- | --- | --- |
| Iteration | `I001`, `I002`, ... | `iterations/I001-short-name/` |
| Candidate principle | `P01`, `P02`, ... | `log/principles.md` |
| Model | `M01`, `M02`, ... | `models/M01-short-name/` |
| Dead end | `X01`, `X02`, ... | `log/dead-ends.md` |
| Decision | `D001`, `D002`, ... | `log/decisions.md` |
| Literature request | `L001`, `L002`, ... | `literature/requests/L001-short-name/` |
| Known result | `K01`, `K02`, ... | `log/known-results.md` |
| Proposal | `N001`, `N002`, ... | `log/proposals.md` |
| Question | `Q1.3` and so on | the programme's question tree |

Records refer to each other by ID.

## The loop

1. **Choose.** Pick the next question from the order of inquiry. Write `brief.md`.
2. **Pre-register.** Write `prereg.md` and commit it before any run.
3. **Build.** Extend a model or add one. Update its `SPEC.md`.
4. **Run and analyse.** Outputs go in `runs/`, scripts in `analysis/`.
5. **Report.** Write `report.md`, including an attempt to state the finding
   without reference to the model, and to derive it.
6. **Review.** A reviewer who did not build the work tries to break it and
   writes `review.md`.
7. **Assess.** Record the verdict in `assessment.md`, then update `log/`.

Every few iterations there is a synthesis: read across `log/` for patterns,
and decide whether the hypotheses need reframing. Each such decision gets a
line in `log/decisions.md`.

## Rules

1. `prereg.md` is committed before any run of that iteration. The commit
   history is the proof of order.
2. Raw outputs are never edited. Every figure and table can be regenerated from
   a script, a config and a seed.
3. Measurement code lives in `lib/` and is tested against cases with known
   answers before it is used on a model.
4. Failures are recorded in the same format as successes.
5. The programme changes only at assessment or synthesis, with a line in
   `log/decisions.md` naming the record that prompted it.
6. A finding is called a principle only after it has been reproduced in a
   second, independently constructed model. Until then it is a candidate.
7. Nothing in a model's rules may refer to prediction or reward it. Predictive
   information is measured by an observer whose removal changes nothing.
8. Build on what is known. Every brief names the entries in
   `log/known-results.md`, `log/principles.md` and `literature/alerts.md` it
   builds on. Every report says how its finding relates to them, and every
   review checks whether the finding was already known.
9. Past programme editions are not specifications. The archive under
   `legacy/archive-2026-12-17/` holds earlier editions of the programme and
   work done against them. Results from it enter through the ledgers. Its
   framing, scope, terminology and priorities do not enter at all. See
   `legacy/archive-2026-12-17/QUARANTINE.md`.

## Record header

Every record in `iterations/` starts with this header.

```yaml
---
id: I001
date: 2026-12-18
question: Q2.1
scope: physics-alone        # or heredity-assumed
standard: existence         # or self-organisation, robustness, explanation
models: [M01@<commit>]
seeds: []
status: planned             # planned, preregistered, run, reviewed, assessed
verdict: pending            # pending, supported, not-supported, inconclusive, withdrawn
---
```

10. **The fundamental question is quoted, not restated.** `programme/FUNDAMENTAL-QUESTION.md` holds the owner's statement verbatim. Every brief opens by quoting its first section and naming which of its items (emergence, localization, directionality, recurrence, compression and reach, limits) the iteration serves and how. An agent's paraphrase of the root is never the authority. If a result seems to call for changing what the programme is trying to show, that is a question for the owner, not a decision.
