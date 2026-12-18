---
id: I007
date: 2026-12-18
status: assessed
verdict: supported, narrowed
---

# Assessment: do exploiters with limited memory create demand for more?

Written by the coordinating session from the report, the independent review
(`review.md`, commit 7f5f568) and the reviewer's thirteen checks. The
review's verdicts are accepted. The theorist was asked to apply the required
changes.

## Verdict

Supported, narrowed. The lead from I005 is real and survives independent
reproduction in linear and nonlinear models with exact information. It is
one robust step, not a sequence. Whether anything follows that step depends
on how a by-product reaches the next consumer and on what form memory takes,
and the iteration settled neither.

## What is now known

Scope: supplied predictors; a chain of well-mixed stocks with no return
path; shares of a fixed supply. Chosen memory assumes heredity.

1. **One robust step, and it needs no forecast.** A consumer that responds
   to its stock with a lag writes into its by-product a structure that a
   reader below needs one more symbol to use. For a lag of one step this is
   an identity with a one-symbol forecaster. The structure comes from the
   delay in the correction, not from forecasting.
2. **A window of k symbols writes structure at lag k + 1** (proved, and
   confirmed independently). Four or more positions down a chain of such
   writers the reader needs k + 1 to k + 2 symbols, and the part beyond k
   carries 15 to 45 per cent of the forecast's value. This needs three
   things: the by-product arriving as a sharp copy one step later (through a
   pool that releases half per step the need is 1 to 2 for every k);
   activity of about three quarters of the sole owner's or more; and
   writers whose reading is noisy by a tenth or less.
3. **It is not a sequence in memory as such.** A reader or writer that keeps
   a few numbers by a recursion fitted to the loop closes the need. With
   memories that look physical, state variables with fixed relaxation times,
   the need below such writers is 2 to 4 symbols and levels off when the
   time constants are spread out, and creeps to 5 to 7 when they are close
   together. At competitive activity a single fitted number left a need
   rising to 5 or 6 (an indication only).
4. **Chosen memory.** With memory chosen against a cost, the window chosen
   rises down the chain (2, 3, 6, 7, 11, 12, an interior optimum) against 1
   to 2 in the passive and fixed-residual controls. At the first three
   positions no window is stable: long windows are invaded by shorter ones
   in a cycle. If value is counted in absolute terms the sequence falls,
   because the supply shrinks faster than the need grows.
5. **Bounds.** Relative fluctuations grow by 1.3 to 2.2 per stage and slow
   where effort is held at zero. Nothing diverges.
6. **The earlier figure.** The ratio of 17 to 25 quoted from the review of
   I005 was inflated by a near-zero denominator. Like for like it is 2 to
   3.4.

After the review the theorist applied all required changes (commit 1899669),
disputed nothing, and recomputed three of the reviewer's results with
independent code; all three agree.

## What was wrong with the process

- The theorist's headline drew a line (window memory against memory as such)
  that rested on a computation which converged in 2 of 21 cases.
- A pre-registered mapping at two activities was not done and not listed.
- One expectation was reported as holding when it fails by its own wording.
- "Derived" was claimed for the archive's assigned rule when both the window
  and the delay are supplied.
- The figure of 17 to 25 went from a reviewer's table into the ledgers and
  to the programme owner without a second look. It is corrected here.

## Changes to the log

- `log/index.md`: I007 verdict and result.
- `log/principles.md`: P25 rewritten with its conditions; P30 added (a
  lagged response writes structure with no forecast).
- `log/dead-ends.md`: X28 (a sequence in window length read as a sequence in
  memory).
- `log/known-results.md`: KL14 (minority game with evolving memory).

## Changes to the programme

None.

## Hints for the theory

- **Delay writes structure.** A consumer does not need to predict anything
  to leave a predictable pattern behind; it only needs to respond late. This
  is a physics-alone statement in waiting: every real consumer has a
  response time. It would explain why the structure an exploiter leaves is
  just beyond its own reach, without anyone placing it there.
- **Mixing erases it.** A by-product that passes through a pool arrives
  smoothed, and the step disappears. So whether exploitation creates a
  further opportunity depends on transport: a sharp, delayed copy creates
  one and a mixed one does not. In space that is the difference between
  advection and diffusion.
- **The form of memory decides whether there is more than one step.** A
  memory tuned to the loop needs little. A memory made of a few fixed
  timescales needs more as writers accumulate, and how much depends on how
  its timescales are spread. What form a subsystem's memory would take when
  nothing designs it is now a question the programme has to answer, and it
  is the same question as what M01 lacks.
- **Small memory can win.** Minority-game work with evolving memory reports
  that short memories win (one abstract, through a tool). The cycle at the
  first three positions here is the same kind of thing. A frontier of memory
  need not be where the returns are.

## Next

No new iteration tonight. For the next session: the same question with
physical transport in one dimension (advection against diffusion between
positions), and writers with fixed-timescale memories at competitive
activity.
