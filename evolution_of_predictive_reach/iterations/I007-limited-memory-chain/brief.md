---
id: I007
date: 2026-12-18
question: Q3.2 (with Q3.1 and Q3.3)
scope: supplied predictors; heredity where stated
standard: explanation
models: []
seeds: []
status: planned
verdict: pending
---

# Brief: do exploiters with limited memory create demand for more?

## Question

The review of I005 found, in one computation, that consumers who forecast
their supply from a short record of their own stock write a new pattern into
their by-product, which readers below them with the same memory cannot use
and readers with more can, and that the pattern carries value the passive
chain does not offer. That is the conjecture of leaf 3.2 in a model where
nothing was placed by hand. The reviewer was explicit that it is not shown
to be a sequence. This iteration tests it properly.

In a chain of well-mixed stocks, each fed by the by-product of the consumers
of the one before, with memory limited and costly at every position:

1. **Does the memory that is worth holding rise along the chain?** With the
   memory at each position chosen to maximise what its holder secures net of
   a cost per unit of memory, given the positions above (there is no return
   path, so positions can be solved in order), what is the sequence of
   chosen memories, and how does it compare with the passive chain and with
   the control named below?
2. **Does each step leave a further one?** Hold a reader at a fixed position
   and raise the exploiters' memory above it one unit at a time. Does the
   memory the reader needs, and the value of having it, rise with theirs,
   stay, or fall? The reviewer found the dependence is not monotone. Map it.
3. **Is it memory, or is it a window?** I003's review showed that a reader
   who keeps a few numbers recursively can make a window reader's grading
   vanish (X20). Answer questions 1 and 2 for window readers, for recursive
   readers with a fixed number of state variables, and for readers who can
   also observe the stock one position up (reach). If a small recursive
   state suffices at every position, say so plainly: the demand created
   would then be for a different kind of memory, not for more.
4. **Is it forecasting, or uptake slope?** Run beside every case the control
   of consumers with the same mean uptake and the same uptake slope who
   forecast nothing (for example taking everything above a fixed residual),
   and the control in which upstream consumers forecast with full
   information. The claim is about what limited-memory forecasting adds to
   these.
5. **What bounds it?** Relative fluctuations grew per stage in the
   reviewer's computation while the mean supply fell. Follow the chain until
   the linear description fails, in a mass-conserving nonlinear simulation
   with non-negative stocks and efforts, and say what happens there: where
   the value peaks, what stops the growth, and whether the chain goes
   unstable.
6. **Who else is reading.** Within a position, consumers who share a
   forecast crowd one another (P22) and competitors overshoot the sole
   owner's activity by about a factor of two (I003). Give results for the
   sole-owner activity and for the competitive one, and say whether the
   answer to question 1 survives.

## Why this one now

It is the one positive lead of the night on self-reinforcement, and it
rests on one reviewer's computation. If it survives, the programme has a
candidate mechanism for leaf 3.2 and a specific thing to look for in a
spatial model. If it does not, by-products join depletion as excluded.

## What is already known

Read these first. State in the report how each constrained the work.

- **I005**: report, theory note, review and the reviewer's scripts
  (`review/R3_forecasters.py`, `review/R4_nonlinear.py` are the starting
  point; reuse them, saying so) and the assessment. **I003**: review,
  assessment, theory note.
- **P20 to P23, P25, P09, P17**; **X11** (the archive's relay assigned by
  rule that each record length writes the lag one beyond itself: say exactly
  how what you find differs from that rule or reproduces it); **X19, X20,
  X22, X23**; **K22**.
- **KL13**: in the minority game, agents of memory m leave structure at
  m + 1 (a tool's summary of Savit, Manuca and Riolo). **KL10, alert A9**:
  escalation of memory in a game between predictors. This iteration is
  close to both. Read what the repository holds on them and search for the
  literature on memory in the minority game and on the bullwhip effect in
  supply chains before claiming anything is new (search and fetch tools and
  the PubMed connector may be used; state reading levels).
- **KL08**: the passive baseline. **KL01, KL07, D015**: one temperature;
  every "value" is a share of a fixed supply. **K14**: the fixed-supply
  control. **P24**: what a neutral frontier does.
- **Rule 7**: supplied predictors.

## Constraints

1. Pre-register before any calculation: the setting, the six questions,
   a stated expectation for each, and what outcome would mean that no
   sequence exists. Fix parameter ranges in advance; do not report one
   parameter set.
2. Nothing placed by hand. In particular the forecasters' weights must be
   what a consumer with that memory would arrive at from the running chain
   (a self-consistent equilibrium), and the report must say whether simple
   adjustment converges to it or has to be damped.
3. Keep apart: information available, information held, and the valued
   part, measured by matched removal.
4. No check that cannot fail. State at the head of each script what outcome
   would contradict the claim.
5. Every main result in the linear model and in a mass-conserving nonlinear
   simulation, with exact information and not a Gaussian equivalent.
6. Classify, do not tune.
7. Where it stops, say exactly where and why.

## Context given

- Programme snapshot: `programme/2026-12-18-programme.md`
- `README.md` rules 1 to 9 and the templates

## What to deliver

- `prereg.md`, committed first
- `theory/I007-limited-memory-chain.md`, assumptions numbered
- `iterations/I007-limited-memory-chain/checks/`
- `report.md` from the template, with "Relation to what was already known"
  and "Novelty"

## Budget and stop rule

About three hours. One process; runs of seconds to a few minutes. Commit and
push work in progress often. Return with a result or a blocker. Do not widen
the question: no return path, no space.
