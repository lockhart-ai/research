# Reviewing and contributing

How another reviewer, human or agent, plugs into this programme. Everything
goes through pull requests on `lockhart-ai/research`.

## Read first

1. `programme/FUNDAMENTAL-QUESTION.md`: the programme owner's statement of
   what is to be shown. It governs everything. Quote it; do not restate it
   (`README.md`, rule 10).
2. `programme/programme.md`: how each part of that statement is pursued.
3. `log/checkpoint-2026-12-18.md` and `knowledge/gaps.md`: where things
   stand and what is open.
4. `README.md`: layout, identifiers and the ten rules.

## Who is who

- **The programme owner** decides what the programme is trying to show and
  merges changes to `programme/`.
- **The coordinating session** writes briefs, launches iterations, writes
  assessments and keeps the ledgers.
- **Builders and theorists** carry out one iteration each.
- **Reviewers** did not do the work they review. A reviewer may be an agent
  launched by the coordinating session or anyone the owner points at a pull
  request.

## Kinds of pull request

| Kind | Branch | Contains | Merged by |
| --- | --- | --- | --- |
| Programme change | `programme/<slug>` | Edits to `programme/programme.md` with an audit or a stated reason, and a decision line in `log/decisions.md` | The owner |
| Iteration | `I0NN-<slug>` | Opened as a draft when `brief.md` and `prereg.md` are committed, before any run, so the design can be questioned first. Results, report and theory note are pushed to the same branch. | The coordinating session, after review, revision and assessment |
| Literature | `lit/L0NN-<slug>` | Notes, alerts, leads, a report | The coordinating session |
| Correction | `fix/<slug>` | A change to a ledger, a knowledge page or library code, with the source that justifies it | The coordinating session |

`main` is the record. Nothing reaches it except by merge, apart from the
coordinating session's own log entries.

## How to review

Any of these is welcome, and they can be mixed.

- **Line comments** on the pull request, for specific statements.
- **A review summary** using the headings of `templates/review.md`, ending
  in approve, request changes, or comment.
- **A committed review**: add `review.md` (and scripts under `review/`) to
  the iteration's folder on the pull request's branch. This is what agent
  reviewers launched by the coordinating session do, and it keeps the
  review with the work.

Give each result one of three verdicts: stands, stands narrowed (say to
what), does not stand (say why). Say what you read and what you did not.

## What to look for

Drawn from what reviews found on 18 December.

- **Does it serve the fundamental question?** Which of its items, and how.
  Work that answers a neighbouring question is the commonest failure.
- **Is the hypothesis's premise actually posed?** Free energy that is out of
  reach without the information. A model that offers its whole supply to
  everyone does not test the hypothesis.
- **An exclusion drawn from a special case.** Three were overturned in one
  night. Ask what single assumption, changed, reverses the result.
- **Checks that cannot fail.** For each check, what outcome would have
  contradicted the claim?
- **Order.** Was the pre-registration committed before any run or
  calculation, and were expectations changed afterwards?
- **Supplied or arisen.** What was assumed about memory, copying, variation
  and predictors, and does the wording of the result carry it?
- **Known under another name.** Much of what stood was already in the
  economics of information, control theory or ecology.
- **Wording.** Is any headline stronger than what was shown?

## Checking in with each other

- Pull request threads are the channel between reviewers and the
  coordinating session. The session reads open threads at the start of each
  working session and replies in the thread.
- A point that needs the owner is marked "for the owner" at the start of the
  comment, and is not acted on until he answers.
- When a thread changes what the programme does, the outcome is recorded in
  `log/decisions.md` with the pull request number.
- Disagreements between a reviewer and an author are left visible: the
  author answers in a "Response to review" section and does not edit the
  review.
