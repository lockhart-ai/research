---
id: I005
date: 2026-12-18
status: assessed
verdict: inconclusive
---

# Assessment: does a chain of by-products supply a sequence of opportunities?

Written by the coordinating session from the report, the independent review
(`review.md`, commit 0bf6691) and the reviewer's checks R0 to R6. The
review's verdicts are accepted. The theorist was asked to apply the eleven
required changes.

## Verdict

Inconclusive on the question asked, with one clear lead. The derivation's
algebra is correct and reproduces. Its headline, that by-products are
excluded as a way for exploitation to create demand for finer forecasts,
does not stand: it holds only when upstream forecasters know the whole
chain's state. When they forecast from a short record of their own stock,
the reviewer's computation shows the reverse.

## What is now known

Scope: supplied predictors, shares of a fixed supply, a chain of well-mixed
stocks with no return path.

1. **A passive chain grades positions by hidden state, with almost no value
   in the grading at short lead.** With consumers that take a constant
   fraction, a reader confined to a window of its own stock's record needs
   one more symbol per position. One symbol still carries 86 to 100 per cent
   of the forecast variance over 800 cases, and two carry at least 98.
   Deeper memory is worth having only when commitment is several steps
   ahead. Stands, as restated theory with a scanned range.
2. **Reach beats memory.** A reader that can observe the stock one position
   up needs no memory. Stands narrowed: it is the model's own recursion, and
   below forecasters the reader must also see their forecast. Known from
   supply-chain work on information sharing (tool summaries).
3. **Fluctuations relative to supply.** They fall as about the inverse
   square root of position when uptake is proportional to the stock and
   geometrically when uptake saturates. Stands with those conditions.
4. **Forecasters who know everything pass the pattern on unchanged.** Below
   them the pattern is the external feed's, larger relative to a smaller
   supply and no harder to read. This is a property of the uptake slope: it
   needs complete exploitation, full information and consumers without
   state, and consumers who forecast nothing and take everything above a
   fixed residual reproduce it. Stands narrowed.
5. **Forecasters with limited memory write a new pattern into the stream.**
   Their delayed correction is a negative feedback with a delay. Readers
   below them with the same memory cannot use the structure it leaves and
   readers with more can, and it carries value. In the reviewer's
   mass-conserving nonlinear simulation, a four-symbol reader at position 6
   secures 3.4 times what a one-symbol reader does below one-symbol
   forecasters, and 17 to 25 times below two-symbol forecasters, against
   1.00 to 1.05 in the passive chain. Relative variance also grows faster
   per stage. Status: one reviewer's computation, itself unreviewed; one
   parameter set in simulation and six in the linear model; window readers
   only. It is not shown to be a sequence: below one-symbol forecasters four
   symbols capture 98 to 99 per cent at every position, and the dependence
   on the forecasters' memory is not monotone.
6. **The logarithmic scaling of chain length and greatest memory with
   supply** is a consequence of valuing supply squared against a fixed cost
   per unit of memory. It appears with one stock and no chain and disappears
   if value tracks relative variance. Not a result about chains. Does not
   stand as stated.

Taken with I003: a pattern in a supply is not destroyed by being exploited.
In one stock it leaves the stock and enters the harvest. A by-product puts
it back in front of the next consumer, and what that consumer finds depends
on what the exploiters knew.

After the review the theorist applied all eleven required changes (commit
bed95a7) and disputed no verdict. The exclusion is withdrawn. A no-forecast
control with the same uptake slope was added and reproduces the growth of
relative variance (1.53 to 1.55 per stage), which confirms that result 4 is
about uptake slope and not forecasting.

## What was wrong with the process

- The derivation assumed away the case that mattered (forecasters with
  limited memory) and then stated an exclusion. The brief asked for the
  outcome that would exclude by-products, which may have invited one.
- Several checks could not fail, again. The baseline "nonlinear" simulation
  was linear.
- Two failed expectations were not listed.
- The coordinating session relayed the theorist's exclusion to the
  programme owner before review, marked as unreviewed. The review reversed
  it.

## Changes to the log

- `log/index.md`: I005 verdict and result.
- `log/principles.md`: P25 (candidate, from a reviewer's computation); P21
  annotated.
- `log/dead-ends.md`: X22 (an exclusion drawn from full-information
  forecasters), X23 (logarithmic scaling read as a result about chains).

## Changes to the programme

None.

## Hints for the theory

- **Where the pattern goes.** Exploitation moves a pattern from the stock
  into the harvest. Whether that is the end of it depends on whether the
  harvest feeds anything. This is the difference between I003 (it does not)
  and a chain (it does).
- **Limited memory is generative.** An exploiter that corrects with a delay
  writes structure it cannot itself read. The memory of the exploiters sets
  what the next reader needs. If this survives a proper test it is the first
  mechanism on record in which exploitation by one predictor creates demand
  for a more capable one, with nothing placed by hand, and it is close in
  form to the relay the archive assigned by rule (X11) and to the minority
  game's result that agents of memory m leave structure at m + 1 (KL13).
- **Reach and memory are substitutes.** Seeing one position up replaces any
  amount of memory. What is costly to see therefore matters as much as what
  is costly to remember.

## Next

I007: the case done properly. Limited and costly memory at every position,
recursive as well as window readers, the exploiters' memory raised step by
step to see whether each step leaves a further one below, with the control
of consumers that have the same uptake slope and no forecast.
