---
id: I009
date: 2026-12-18
status: assessed
verdict: supported, narrowed
---

# Assessment: durability, lead and forecasting under competition

Written by the coordinating session from the report, the independent review
(`review.md`, commit cf577e8) and the reviewer's checks R1 to R4. The
review's verdicts are accepted. The theorist was asked to apply the required
changes.

## Verdict

Supported, narrowed. Within its class (uptake linear in the stock; the only
decision is when to build) the results stand and reproduce. Three of them
are properties of that class and not of consumers in general, and the
absence of a loop is largely entailed by how little the designs were allowed
to decide.

## What is now known

Scope: heredity assumed; forecasts and signals supplied; one well-mixed
stock; shares of a fixed supply and persistence. Break-even stock means the
constant stock at which a design neither grows nor shrinks.

1. **Without any signal, one design persists: the one with the lowest
   break-even stock.** No two coexist. This is the minimum-resource rule and
   holds for uptake linear in the stock. With saturating uptake and no
   signal, 37 of 448 pairs coexist (each can invade the other), with
   break-even stocks differing by up to 20 per cent. That too is known
   ecology.
2. **A signal can rescue an inferior design, within a band.** A design whose
   break-even stock is a few per cent too high can persist, and can displace
   a faster one, if it times its building on a signal. For long-lead designs
   the band runs from nothing (when the reserve leaks) to 21 per cent (at
   the largest fluctuation), about 6 per cent in the central case. For
   shorter-lead designs it is about twice as wide. A forecast is therefore
   not what lets a large, slow design persist; it helps the fast more.
3. **Most of that rescue is tracking.** Signals taken from the present stock
   rescue many more designs than forecasts of the feed do (52 against 6 of
   108), and three fifths to nine tenths of what the stock signal does is
   knowing the present stock.
4. **A ceiling on the value of timing** (proved, for a rare design): no
   signal adds more than the mean shortfall of capacity's return below the
   reserve's. From it, the value of a timing signal per unit of capacity
   falls with size. Whether a large design can better afford memory depends
   entirely on how the cost of memory is assumed to scale (X23 again).
5. **A resident erases structure slower than its own response time**, with
   no forecast, in the linear regime; at large fluctuations the fastest
   resident leaves about twice the predicted variance. This is the same
   statement as P29 with turnover in place of commitment lead.
6. **No loop, in this class.** With heredity acting on size and memory, over
   fourteen scenarios, against the ablation and ranked against shadow
   traits, the population moves to shorter leads or not at all. One step
   toward larger designs appears only when memory has a fixed cost per unit
   that the smallest cannot bear. The reviewer shows why this says little:
   when designs may also choose which kind of capacity to build, that choice
   beats timing alone in 18 of 18 cells under perfect foresight. The designs
   here could not make it.
7. **On the measure.** Value by matched removal can credit a rule that does
   worse than no forecast. The value of information with both sides
   optimised is the measure to use. The signs of I003's and I005's results
   are unchanged, but their positive values are gross of the cost of
   modulation.

After the review the theorist applied all required changes (commit 78af2a6)
and disputed nothing. Reruns with the value of information as the measure:
about half of the entries that were positive under matched removal have no
value; with equal-power criteria long-lead rescues are 17 to 21 of 108;
tracking accounts for 0.70 and 0.81 of what a perfect forecast rescues.

## What was wrong with the process

- Three first-draft exclusions were overturned by the theorist's own later
  checks, which was right, but those checks were not pre-registered.
- The build rate and the replacement scheme departed from the
  pre-registration. The reviewer reran at the registered rate; no sign
  changes.
- Counts in two output tables were printed with unpaired standard errors.
- A rescue criterion had less power for slow designs.
- The reviewer was stopped once by a server restart and repeated the
  interrupted runs.

## Changes to the log

- `log/index.md`: I009 verdict and result.
- `log/principles.md`: P32 (a ceiling on the value of timing; rescue bands).
  P28 and P29 annotated.
- `log/dead-ends.md`: X31 (matched removal as the measure of value), X32 (a
  loop test in which timing is the only decision).

## Changes to the programme

None to the document. For the next revision, leaf 1.1 should name the value
of information with both sides optimised as the measure of what a forecast
is worth.

## Hints for the theory

- **Forecasts favour the fast.** In every setting tried tonight, a shared
  forecast is worth most to whoever acts on it soonest (P29, and item 2
  here). If large, slow subsystems hold more predictive information, it is
  not because timing signals are worth more to them.
- **What to build matters more than when.** The one decision that beat
  timing everywhere was the choice of what kind of capacity to build. That
  is a decision about structure, and it is where a longer-lived design's
  information would have to act. It also connects to P27: a choice among
  kinds of capacity with different lifetimes is a commitment across several
  leads at once.
- **Coexistence needs nonlinearity.** With linear uptake nothing coexists
  without a private signal. With saturating uptake fast and slow coexist
  unaided. Any model meant to hold a graded population of predictors needs
  the second.

## Next

Not tonight. For the next session: the loop test under saturating uptake
with a second decision (what kind of capacity to build).
