# How the work runs

The working agreement between the programme owner, the coordinating session
and the independent reviewer. Adopted on 18 December 2026 (decision D020 in
`log/decisions.md`). `REVIEWING.md` says how to review; this file says what
happens in what order, who decides, and what the code must look like.

The agreement is new. While it is being settled, the coordinating session
checks in with the owner at each merge. Changes to this file are recorded in
`log/decisions.md`.

## What governs

`programme/FUNDAMENTAL-QUESTION.md` holds the owner's statement of what is to
be shown, in his words. Every proposal quotes it and says which part it
serves. It is quoted and never restated (`README.md`, rule 10). If a proposal
or a result cannot be tied to it, the work is not done.

## One iteration is two pull requests

| Step | Who | What | Ends when |
| --- | --- | --- | --- |
| 1. Proposal | Coordinating session | Chooses the next experiment from the programme's order of inquiry (`programme/programme.md`, leaf 6.3) and the open gaps. Opens a pull request on branch `I0NN-<slug>-proposal` containing `brief.md`, `prereg.md` and any design note, in `iterations/I0NN-<slug>/`. | The pull request is open. |
| 2. Review of the proposal | Astra | Reviews the design before anything is run. The coordinating session answers in the threads and revises on the same branch. | Astra's latest review leaves no substantive concern open (see "Accepted"). The coordinating session merges. |
| 3. Build and report | Builders, a theorist where needed, and an internal reviewer, all launched by the coordinating session | Work on branch `I0NN-<slug>-results`, from `main` after the proposal is merged. The builder writes the model and runs what was registered. The internal reviewer, who did not build it, reruns a sample and checks the order of commits. The coordinating session writes the assessment, the ledger entries and a section of proposed next steps, and opens the second pull request. | The pull request is open. |
| 4. Review of the results | Astra | Reviews the results, the analysis and the proposed next steps. | Accepted as in step 2. The coordinating session merges, and the next proposal starts from the accepted next steps. |

### What each pull request must contain

**Proposal.**

- The fundamental question, verbatim, and the part of it this iteration serves.
- The one question the iteration answers, and what its answer would change.
- What is already known, in the ledgers and in the literature, and what this
  adds beyond it.
- The system, stated without reference to prediction; which of the four
  capacities (holding a record, copying, variation, selection) are supplied
  and which are left to arise (`programme/programme.md`, leaf 0.2).
- The pre-registration: unit, quantity, statistic, controls, the outcome that
  would count for, against and as inconclusive, tolerances, number of
  repeats, and what is fixed before the runs.
- What it does not test.
- Budget and stop rule.

**Results.**

- The model and its `SPEC.md`, tests, run records and analysis scripts.
- `report.md` from the builder: what was run, what came out, deviations.
- `review.md` from the internal reviewer: what was rerun and whether it
  matched, checks that could have failed, verdict on each result.
- `assessment.md` from the coordinating session: what stands, what stands
  narrowed, what does not; entries for the ledgers in `log/`; and **proposed
  next steps**, each tied to the fundamental question.

### Rules that hold throughout

- **Nothing registered is run before the proposal is merged.** Design
  calculations that involve no run of the system (for example, working out
  how much there is to know in a candidate environment) may be done for the
  proposal. They are committed with it and described in it.
- **The pre-registration is fixed at merge.** A later change is an addendum
  with its reason, committed before the runs it affects, and listed in the
  results pull request as a deviation.
- **A result is not reported as a result until it has been reviewed.** The
  coordinating session does not relay headlines from a run in progress.
- **Disagreements stay visible.** The author answers a review in the thread
  or in a "Response to review" section and does not edit the review.

## Reproductions

Alongside iterations there is a track of reproductions: published models
rebuilt, matched to the numbers their papers report, then probed with one
registered measurement of our own (`reproductions/README.md`, decision
D022). They go through the same two steps. A proposal names the paper, the
exact equation, figure or number to match, how close counts as a match,
and the one step beyond; one proposal pull request may cover several
reproductions. Each reproduction then has its own results pull request.
Branches are `reproductions/<slug>`.

## Accepted

A pull request is accepted when Astra's most recent review, made on the
current head commit, leaves no substantive concern open, and every thread has
a reply. Verdicts on individual results use the vocabulary in `REVIEWING.md`:
stands, stands narrowed, does not stand. A note marked for later (for
example, something to apply when the next test is registered) does not hold
up acceptance; the coordinating session records it in the iteration's
assessment or the next brief.

Astra's reviews examine design and interpretation and say what was and was
not checked. They do not rerun models. That is why step 3 includes an
internal reviewer who does.

## Who merges

| Kind of pull request | Merged by |
| --- | --- |
| Proposal or results of an iteration | The coordinating session, once accepted |
| Literature (`lit/…`) and corrections (`fix/…`) | The coordinating session, once accepted, or directly when Astra has not been pointed at it and the change only records a source |
| A change to `programme/programme.md` | The coordinating session, once accepted and with the owner's go-ahead |
| `programme/FUNDAMENTAL-QUESTION.md` | Only the owner changes it |

The coordinating session writes its own log entries (`log/overnight-*.md`,
decision lines, index rows) directly to `main`.

A point that needs the owner is marked "for the owner" at the start of a
comment and is not acted on until he answers.

## How the code is written

These apply to every model, analysis and design script from I010 on. The
owner set them on 18 December 2026 after finding earlier models unreadable.

- **Languages.** Python for analysis, measurement, plotting and anything that
  is not a hot loop. Rust for simulation cores and other heavy computation.
  No other language for new work, and no C. (The reaction-diffusion model
  `models/M01-rd-spots` is in C and stays as the record of what was run.)
- **Meaningful names for everything.** Variables, functions, fields,
  parameters, files and command-line options are named for what they are:
  `regime_switch_probability`, not `q`; `charge_needed_to_copy`, not `E`. No
  single-letter names except an index in a short loop or a symbol in a
  formula quoted in a comment beside it. Where a note or paper uses a symbol,
  the code uses the name and the model's `SPEC.md` gives the symbol in a
  table.
- **Flat, named steps.** No deeply nested loops. A loop body that needs
  more than a few lines becomes a function with a name that says what it
  does. Data that belongs together lives in a named structure, not in
  parallel arrays indexed by number.
- **Readable by a person who was not there.** Each file opens with what it
  does and the vocabulary it uses. Each model has a `SPEC.md` that states the
  rules of the system in sentences, in the order the code applies them, so
  that the code can be checked against it. Constants are named and defined
  once. No magic numbers in the body of the code.
- **Parameters live in a file.** Every run is started from a parameter file
  with named fields, committed beside its output, with the seed and the
  commit of the code that ran it.
- **Tests with known answers.** Each model and each estimator has tests
  against cases whose answer is known in advance, and the tests say what
  outcome would have failed.
- The internal reviewer checks readability and names as well as numbers, and
  can send work back on that ground alone.

## Working unattended

When the owner is away, agents may use the search tool, the fetch tool and
the literature connectors. They do not download from the shell, install
packages, or read or write outside their own worktree (apart from scratch
space). A failed fetch is recorded and skipped. Anything that would raise a
permission prompt waits for the owner.

## Mechanics

- One git worktree per agent, one branch per task.
- Pull requests are opened and read through the GitHub REST interface
  (`gh api repos/lockhart-ai/research/pulls …`); the `gh pr` commands do not
  work in this environment.
- Astra posts through the owner's GitHub account and signs each review
  "Astra · Independent review" with the commit reviewed.
- The coordinating session is called Pyxis (the compass) and signs its
  pull request comments "Pyxis · Coordinating session". It posts through
  the same account, so the signature is how the two are told apart.
- **A watcher after every pull request.** As soon as the coordinating
  session opens a pull request, or pushes a revision in answer to a review,
  it sets a check that runs every five minutes: read the pull request's
  reviews, line comments and conversation, and act on anything new (answer
  in the threads, revise, and merge once accepted). The check renews itself
  until the pull request is merged or closed. If three hours pass with
  nothing new it stops and the session tells the owner.
- The coordinating session also reads open threads at the start of each
  working session and when the owner says a review is in.
- The owner can switch the watcher off, for instance while he is talking
  with the reviewer about something else. It then stays off until he says
  a review is in.
