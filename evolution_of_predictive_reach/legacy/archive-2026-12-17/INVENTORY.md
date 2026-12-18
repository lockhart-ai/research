# Inventory of the archive of 17 December 2026

Task A001. Written 17 December 2026 on branch `inventory/A001-archive-results`.

This file lists what the work in this archive found, under what conditions,
and how each finding was checked. It is the way in that `QUARANTINE.md`
refers to. It records results only. It takes no question, scope, priority or
standard from the archive's programme editions, which were not read for this
inventory (see "What was not read" at the end).

Nothing here changes a ledger. Proposed ledger entries are in
`PROPOSED-LEDGER.md`, for others to decide on.

## How to read an entry

Every section has the same parts: what the item is; the question it answered,
restated in the current programme's terms; the model and everything in it
that was set by hand; the findings, numbered so that they can be cited (for
example `M5.4`); how each was checked and what verdict it got; the
self-checks run for this inventory; what the item does not show; the
standard and scope it could honestly claim under `programme/`; and its
overlap with the current ledgers (K, P, X) and with iteration I001.

Strength of evidence uses five words, always in this sense:

| Word | Meaning here |
| --- | --- |
| derived | There is a written derivation or proof in the item. |
| simulated | A numerical calculation or simulation by the item's own author. |
| independently audited | Recomputed inside the archive by someone other than the author of the thing checked, or by a second method that shares no code with the first. |
| reviewed | A review verdict is recorded in the archive (the research log or a coordinator's review). |
| exploratory and unreviewed | Files exist; no writeup verdict, no audit, no review. |

"Run here" means a check script was copied to a scratch directory outside the
repository and run for this inventory with `python3 -I` (Python 3.13.18,
NumPy 2.5.3, SciPy 1.18.1; the archive used Python 3.12.16, NumPy 2.3.5,
SciPy 1.17.0). A pass means the script's own assertions held and its printed
numbers matched the stored outputs or the writeup. It does not mean the
research was repeated.

"Overlap" is stated against the ledgers as they stood when this branch was
cut (K01 to K13, P01 to P06, X01 to X07, at commit 1b0f26c). Entries added
to `main` since then (P07, P08, X08, X09, KL01 to KL06) are cross-referenced
in `PROPOSED-LEDGER.md`, section 4.

Two things are marked throughout: **recorded** (the archive says it) and
**my reading** (an inference made for this inventory from the files).

Paths are relative to this folder, `legacy/archive-2026-12-17/`.

## Old terms and their translation

| Archive term | Current term | Note |
| --- | --- | --- |
| depth, memory size, rung, slot, bits of a type | the capacity of a type's record, in retained symbols or bits | Capacity, not predictive information. The archive often scores both. |
| ladder | a sequence of opportunities, each needing more capacity than the last | In most archive models the sequence is prescribed by hand. |
| frontier, H90 | the greatest capacity (or score) held by a type that persists above a density threshold for a stated share of a late window | Matches the programme's "greatest capability sustained over a specified interval". |
| host, parasite, pair, observer, solitary, consumer, carrier, reader | declared agent types with heritable capacity | No clean translation to "subsystem identified by a rule fixed in advance". These are agents put in by the modeller. |
| harvest, yield, work bound | gross power credited to a type | In the priced ladder, relay and trace models this is set equal to an information score (see A04, A05). |
| access, loss avoidance, efficiency | the three sources of advantage in programme leaf 1.4 | Same sense. |
| self-financing, reinvestment | programme leaf 1.4 (what the return can sustain) | Same sense. |
| reach | extent per bit of capacity | Same as the programme's "predictive reach". |
| stage 1, possibility | closest to the existence standard | No exact translation. It is a standard from a superseded edition and is not used below. |
| necessity, requirement defeated | programme leaf 1.2 (when a forecast is physically necessary) | Same sense. |
| stigmergy, mark, residue, trace | environmental record | Same sense. |

## Contents

- Model packages: M1 self-financing review, M2 nested ladder, M3 priced
  ladder and relay, M4 coevolution, M5 predictive frontier, M6 thesis note,
  M7 prediction limits.
- Assignments: A01 cues, A02 optics, A03 financing, A04 ladder audit, A05
  environmental traces, A06 literature.
- Exploratory groups: E1 to E6.
- The archive's research log.
- Summary table against the four parts of the root question.
- Which models prescribe their opportunities.
- Self-checks run, and what was not read.

# Model packages

## M1. Self-financing: independent review of the July 2026 manuscript

`02_Models/01_Self_financing/`

**What it is.** The July 2026 manuscript (byte-identical to
`legacy/july-2026-manuscript/`, already K01 to K13), a three-page independent
review of it (`reinvestment_review.pdf`), the review's script
(`reinvestment_checks.py`, which states "no author code required") and its
two output tables.

**Question, in current terms.** Leaf 1.4: does the bounded self-financing
loop of K11 behave as the manuscript says, and what does its reinvestment
optimum depend on?

**Model and what was set by hand.** The manuscript's machine: 200 memory
slots, a matched predictive and nuisance pair, an external clock, a
402-state resource network, all rates and energies. The review adds two
controls (a fixed external supply rate, and removal of the return channel)
and a first-passage calculation from the empty state. No agents, heredity
or selection. A designed device.

**Findings.**

- M1.1 (recorded). The review reproduces the manuscript's reference case at
  return number 4: optimum reinvestment fraction 0.50409, net copy power
  7.45051, and the finite-cycle saving of 0.380456873 per predictive update.
  Moving from a fraction of 0.5 to the optimum improves output by 0.014%.
  Finite-network optima against the predicted inverse square root: 0.6766
  against 0.6667, 0.5041 against 0.5, 0.4026 against 0.4, 0.3352 against
  0.3333, 0.2512 against 0.25.
- M1.2 (recorded). The optimum exists only because reinvesting raises the
  future supply of return packets. Replace the return attempt rate (0.01 per
  predictive slot) by a constant 0.985156, which gives the same net packet
  current at a fraction of 0.5, and hold it constant across the sweep: the
  best allocation falls to zero reinvestment (net copy power 14.89 at zero
  against 7.449 at 0.5). With the return channel removed in both directions,
  the mean number of predictive slots is 0.0078 and net copy power is
  −0.000294.
- M1.3 (recorded). The threshold result describes a seeded, deterministic
  limit. At a reinvestment fraction of 0.30, just above the threshold of
  0.25, that limit settles at 33.33 predictive slots. The finite network
  averages 3.66, spends 85.45% of its stationary time with none, and
  averages 25.18 when it has at least one.
- M1.4 (recorded). From the empty state at a fraction of 0.5, the first
  predictive slot is created by a reverse copy that draws work from the
  output reservoir, followed by a build, with probability 0.999679. Direct
  seeding by reverse loss has rate 6.23e-9 against 3.88e-5. The mean wait is
  about 51,526 time units.
- M1.5 (recorded, as review objections not resolved in the archive). The
  first cycle after a slot is switched is not accounted for: the memory
  still tracks the old signal, giving a mismatch of 0.5 against 0.095 for an
  established predictive slot. The headline result holds at the level of
  mean power with an imposed source rate; whether a finite account can
  cover each payment is open. The order of limits in the manuscript's
  appendix H (throughput of the single buffer as the number of slots grows)
  is unstated.

**How checked, and verdict.** Independent numerical reconstruction of the
two-state work moments and the 402-state stationary generator from the
manuscript's stated parameters, by the reviewer. Reviewer's verdict: "I'm
persuaded by the bounded construction under the stated mean-power rule."
Independently audited. No response from the manuscript's author is in the
archive.

**Self-checks run here.** `reinvestment_checks.py`: pass (0.7 s). It printed
every number quoted above. `05_Exploratory/Self_financing/check.py` (an
earlier draft of the same check): ran, same values.

**What it does not show.** Anything beyond the manuscript's own limits
(K13). The review states its slow results "do not simulate a finite work
account or a growing population".

**Standard and scope.** Existence, for a designed device with memory,
clock and capacity supplied. Physics alone in the sense that no heredity is
assumed. Not self-organisation.

**Overlap.** Narrows K09 (M1.3), K10 (M1.2), K11 (M1.3, M1.5) and adds a
number to K13 (M1.4). Bears on P05. None with I001.

---

## M2. Nested ladder: "A ladder of gradients"

`02_Models/02_Nested_ladder/`

**What it is.** A five-page note and `ladder_checks.py`. The text is
identical to `legacy/notes/ladder_of_gradients.pdf` (the PDF bytes differ,
the extracted text does not) and the script is byte-identical to
`legacy/notes/ladder_checks.py`. It is the independent exact solution that
`legacy/README.md` cites as agreeing with P01 to P03.

**Question, in current terms.** Leaf 3.1, in its weakest form: given a
prescribed sequence of sources in which type k can tap sources 1 to k,
which types persist?

**Model and what was set by hand.** K renewable sources with supplies S_j,
recovery rate, uptake coefficient, upkeep c per capacity unit, copy energy e
per unit, turnover d. Type k uses sources 1 to k at once. All of it is set
by hand, including the nesting. Types with heritable capacity are assumed.
No variation process: the equilibrium assumes "no continuing mutation".
**Nothing in the equations computes prediction or memory.** The note says
so: "the equilibrium results also apply to any trait that unlocks a nested
set of resources".

**Findings.**

- M2.1 (recorded, derived). Exact equilibrium by pooling adjacent sources
  until block means strictly decrease. Only the last type in each block
  whose mean exceeds the break-even power per unit u = c + e·d survives.
  The blocks are the faces of the least concave majorant of cumulative
  supply. All K types coexist exactly when supplies strictly decrease and
  the last exceeds u. This is the basis of P01 to P03.
- M2.2 (recorded, derived). From any state with all eventual survivors
  present at positive density, the system converges to that equilibrium (a
  Lyapunov function is given).
- M2.3 (recorded, derived and simulated). For K supplies drawn
  independently from one continuous distribution above u, the expected
  number of coexisting types is the harmonic number H_K, about ln K. Exact
  against simulated means over 20,000 ladders: 2.9290 against 2.9227 ±
  0.0083 (K = 10), 5.1874 against 5.2073 ± 0.0133 (K = 100), 7.4855 against
  7.4914 ± 0.0171 (K = 1,000).
- M2.4 (recorded). A lineage can skip a step. For supplies (3, 0.5, 2.5)
  and u = 1, type 2 cannot invade type 1 but type 3 can if introduced
  directly. "A ceiling inferred from single-step mutations depends on the
  mutation process." Source of X02.
- M2.5 (recorded, derived). Depletion alone can reverse selection between
  two types while the new source stays untouched. The growth advantage of an
  adjacent mutant is (S_{k+1} − mean current return of the first k sources)
  / (e(k+1)). If the new source is weaker than the initial average but
  stronger than u, the mutant first loses relative frequency and then gains
  as consumption lowers the shared average. A control with a common copy
  energy removes the effect: the shared sources cancel.
- M2.6 (recorded, derived). Under a stated timing rule, the time to reach
  type m grows as m(m+1)/2, so the greatest type grows as the square root of
  time even though every step is favoured. Under neutral branching the
  single largest type can advance linearly. Source of X01.
- M2.7 (recorded, derived). A gate for one task: a uniform j-bit word must
  be reported from m retained bits, and Pr(correct) is at most min(1,
  2^(m−j)). The note states this "constructs a gate for a single task" and
  that the ecological equations contain no such trials.
- M2.8 (recorded, derived). At equilibrium total upkeep and replacement
  equal the power the sources replenish. A bounded total supply and a
  positive least viable density cap the largest sustained capacity. "Adding
  accessible structure alone cannot remove this bound at fixed u."

**How checked, and verdict.** Derived; direct integration reproduced the
three worked examples to within 1e-8; 1,000 random tests of balance, growth
and feasibility. Independently audited in A04, which enumerated all 64
possible resident sets and got the same survivors. No separate review
verdict.

**Self-checks run here.** `ladder_checks.py`: pass (4.9 s).

**What it does not show.** That the trait is memory or prediction; where
the nested sequence comes from; how any type first arises.

**Standard and scope.** Existence, heredity assumed, sequence prescribed.

**Overlap.** P01, P02, P03, X01, X02, X05. M2.2, M2.3, M2.5 and M2.8 are
not in the ledgers. None with I001.

---

## M3. Priced ladder and relay

`02_Models/03_Priced_ladder/`

**What it is.** The supplied model `priced_ladder.py` (byte-identical to
`legacy/priced_ladder.py`), a four-page review that also proposes an
extension, the extension's code `priced_relay.py` (byte-identical to
`legacy/notes/priced_relay.py`), and two result files. The review text is
identical to `legacy/notes/priced_ladder_review.pdf`.

**Question, in current terms.** Leaves 3.1 and 3.2: when the return to a
longer record is set by the statistics of a signal, which record lengths
persist; and can consumers' own activity make a longer record worth more?

**Model and what was set by hand.**

- Fixed-signal model. A stationary, marginally fair binary signal whose
  lag structure is chosen by hand (for example lags 1, 3 and 6 with weights
  0.15, 0.25 and 0.40). A type of depth k retains the last k symbols. Its
  income is the supply scale A times the remaining resource times W(k),
  where W(k) is the mutual information between the last k symbols and the
  next one. Cost is one unit per retained symbol. Two sharing rules: one
  rival resource, or a separate renewable supply for each increment of W.
- Relay extension. One rule is added by hand: a depth-k consumer feeds its
  oldest retained bit back into the signal one step later, so the density of
  depth-k types becomes the weight of lag k+1. The signal is assumed to
  equilibrate faster than the population. 20% of symbols are fresh.
- In both, **income is the information score itself**. A04 states the
  consequence: "the information score enters growth directly. Removing the
  observer's calculation would change the dynamics."
- Types with heritable depth are assumed. Each new depth is introduced by
  the modeller at density 1e-5.

**Findings.**

- M3.1 (recorded, derived). The gain from one more retained symbol is
  W(k) − W(k−1) = I(Y_t; Y_{t−k} | Y_{t−k+1..t−1}).
- M3.2 (recorded). Mixed signal: pooled slopes 0.065309 and 0.036681. At
  unit cost, depth 3 is viable above A = 15.312; separate supplies also
  support depth 6 above A = 27.262; one rival resource keeps only depth 3.
- M3.3 (recorded). A profitable type can be unreachable by single steps. At
  A = 80, against a settled depth-3 population, rare challengers of depth 4,
  5 and 6 grow at −0.2495, −0.3884, −0.2192 (one rival resource) and
  −0.2474, −0.3393, +0.9672 (separate supplies). Depth 6 invades directly;
  both intermediates fail. A second instance of X02.
- M3.4 (recorded). Relay, A = 320. Depth 2 grows at +4.7561 when rare
  (matched control −0.5000), depth 3 at +0.6034 (control −0.3333), depth 4
  declines at −0.2222 (control −0.2500). Final densities 10.6884, 16.2475,
  5.4604. The largest real part of the linearisation's eigenvalues is
  −0.1809. Edge rule: at resident break-even the next depth grows iff
  W(m+1) − W(m) > W(m)/m.
- M3.5 (recorded). The sequence stops at depth 2 for A = 20 and 80 and at
  depth 3 for A = 320 and 5,000. Thresholds on the tested branches:
  A ≈ 16.581 and 119.887.
- M3.6 (recorded). Three measures move differently as residents
  accumulate (A = 320): the deepest resident's score W rises 0.0405, 0.1533,
  0.3131 bits; the full predictive potential of the signal falls 0.4663,
  0.3688, 0.3247; excess entropy goes 0.8920, 0.8763, 0.6727 (0.5310 before
  any resident). "The whole trajectory is nonmonotone."

**How checked, and verdict.** The reviewer reproduced all four signal
examples and all seven supply settings of the supplied model. The relay is
the reviewer's own proposal, checked for local stability and from two
starting mixtures. Independently audited in A04 (see there for the verdict,
which narrows the relay result considerably). The reviewer's own statement
of standing: "the delay rule supplies that missing connection by
assumption", and "a decomposition into conditional information increments
does not establish that those increments can be independently depleted or
renewed".

**Self-checks run here.** `priced_ladder.py`: ran, survivors match (0.5 s).
`priced_relay.py`: ran, reproduces the thresholds and the table above
(2.2 s). Both pass.

**What it does not show.** A physical cost of relaying or of reading a
shared signal; why a relaying type would not be displaced by one that
withholds its output (proposed in the review, not run); any financing of a
new type; any access to work beyond the original signal (A04 shows there is
none).

**Standard and scope.** Existence, heredity assumed. The fixed-signal
model prescribes its opportunities outright. The relay generates each new
opportunity from the residents, but through a rule that places it exactly
one step beyond the deepest resident's record. Neither meets the
self-organisation standard, and both break the current rule 7, because the
score that an observer would measure is the income.

**Overlap.** The "priced ladder" row and the p05 note in `legacy/README.md`;
X02. A04 and A05 supersede the relay's headline. None with I001.

---

## M4. Coevolution: host and parasite arms race

`02_Models/04_Coevolution/`

**What it is.** The supplied simulation `coevolve.c` and `sweep.py`
(byte-identical to the copies in `legacy/`), a five-page review with an
exact equilibrium (text identical to `legacy/notes/coevolution_review.pdf`),
its script, per-seed results and two result summaries.

**Question, in current terms.** Leaf 3.3, the arms-race candidate: can
competition between a predictor and something that predicts it sustain
growing record capacity over a fixed supply?

**Model and what was set by hand.** Hosts and parasites, each with a
heritable depth. All hosts draw the same abiotic power per head whatever
their depth. A parasite of depth k can exploit hosts of depth at most k. A
host of depth n costs n. Mutation and immigration of depth-1 parasites are
supplied. **The benefits are assigned by depth.** The review: "the code
assigns those benefits by depth. It never generates a host signal or runs a
predictor."

**Findings.**

- M4.1 (recorded, derived and simulated). Exact deterministic equilibrium:
  the deepest resident host h and parasite p are the largest integers with
  h(2h−1) < S and p(2p+1) < S, where S = 0.531 A. Both approach the square
  root of S/2. Mean host depth, theory against runs: 1.500/1.503 (A = 20),
  2.500/2.516, 4.973/4.949, 9.500/9.514, 18.622/18.641, 37.000/37.126
  (A = 20,480). Hosts without parasites stay at 1.002.
- M4.2 (recorded). The fitted exponent of 0.499 relates late depth to
  supply across runs. "It says nothing by itself about speed through time."
  Within a run the greatest depth reaches about 72 by time 600 and the mean
  then falls as shallow hosts regain share.
- M4.3 (recorded, derived and simulated). If every shallower parasite still
  earns a fraction ε of the full return, host depth is at most 1 + ⌊1/ε⌋.
  At 8% the bounds are 13 for hosts and 12 for parasites; equilibrium mean
  depth 7.261; simulated 7.275, 7.336, 7.318 at the three largest supplies.
  If the 8% applies only one step short, the curve is almost unchanged.
- M4.4 (recorded, derived). More depth goes with less external harvest. At
  A = 320 the power entering hosts is 160.92 with parasites and 168.92
  without. Upkeep as a share of supply tends to 3/4.
- M4.5 (recorded, derived). A depth-1 host that paid b for an unreadable
  output would invade whenever b < 8 at A = 320. The equations do not
  determine that cost. Source of X03.
- M4.6 (recorded, derived). A Lyapunov argument gives convergence of time
  averages. Removing immigration shifts mean depth from 37.13 to 33.99 at
  the largest supply; charging the expected child depth shifts it to 36.88.
- M4.7 (recorded, proposed and not simulated). An explicit signal that would
  give the attack rule: a host that copies its output from n steps ago with
  10% flips. Then I(Y_t; last k outputs) = 0.531 bits if k ≥ n and zero
  otherwise, and past–future information is n × 0.531 bits.

**How checked, and verdict.** Exact equilibrium checked against 102 runs
(three seeds per parasite treatment). Independently audited by the
reviewer. No separate review verdict.

**Self-checks run here.** `coevolution_checks.py` without `--simulate`:
pass (0.2 s), matches `results/verified.txt`. The simulation option (102
runs of 3,000 time units, needs gcc) was not run.

**What it does not show.** Any prediction being performed; any new access
to work (the prize is fixed and the external harvest falls); a cost of
hiding.

**Standard and scope.** Existence, heredity assumed, loss avoidance over
a fixed supply, opportunities assigned by rule.

**Overlap.** P04 (the leak bound is its opacity ceiling), X03, and the
`coevolve.c` row and p06 note of `legacy/README.md`. M4.4 is not in the
ledgers. None with I001.

---

## M5. Predictive frontier: partners, eavesdroppers and paid upgrades

`02_Models/05_Predictive_frontier/`

**What it is.** A nine-page writeup, a stochastic simulator with integer
work accounts (`assembly.cpp`), a driver, analysis scripts, a summary table
of 356 runs over 46 conditions (`all_cases.csv`) and the two original
coordination files in `original/`. This model is not in `legacy/`. The 362
per-run CSV files are not in the repository; `FILES.csv` lists them.

**Question, in current terms.** Leaves 1.4, 3.3 and 4.1. When the work
gained through a forecast is the only thing that can buy more forecasting
capacity, does the greatest sustained capacity rise, does it stop when that
reinvestment is removed, and what do simpler types do meanwhile?

**The model.** Three kinds of agent. A solitary unit earns a fraction s of
what a successful pair earns. A pair has an emitter that announces an
n-bit word and a receiver that holds j bits; it earns the full amount when
the receiver names the word. An observer with k bits intercepts a pair when
it names the word too, destroying the pair, keeping half of its stored
structure and dissipating half. All hosts draw on one finite external flow;
power per host is P = S/(1 + X), X the total host density. A pair costs
2 + (n+j)/2 structural units, an observer 2 + k, a solitary 2.

**What was set by hand** (from the writeup, the README and `assembly.cpp`):

1. The agents, their three roles, and heritable configuration: copies
   inherit the parent's (n, j).
2. **The success rule.** No word is ever emitted and no memory is ever
   run. The receiver's success probability 2^−(n−j)+ and the observer's
   2^−(n−k)+ are written directly into the capture and death rates. They
   are derived in the writeup as the optimum for a uniform n-bit word and a
   j-bit record, and the README says "the simulation samples payoffs
   directly from this rule, without simulating a memory circuit".
3. **The sequence of opportunities.** Every further bit of word halves the
   success of every incumbent observer at or below the old depth, at a
   fixed price of half a unit per component. The writeup: "the model
   supplies the ability to double the number of settings." The rungs are
   therefore identical gates supplied in unlimited number. What the
   dynamics supply is the reason to take the next one, namely observers
   catching up.
4. **The reinvestment rule refers to the measured quantity.** A fraction η
   of the "dividend" is set aside for additions, where the dividend is the
   part of a pair's income attributable to prediction,
   P(1 − s)(a_nj − 2^−n), computed in the code from q = min(n, j), the
   pair's predictive bits. Under the current rule 7 this is a rule that
   refers to prediction and rewards it.
5. Prices, the 80% construction share, the 10% useful load, the loss rate λ
   per component, founder densities, the density threshold of 0.5 and the
   90% persistence criterion ("a descriptive choice").
6. **Variation.** In the main family (`parts`) hosts have no variation at
   birth (the code sets the mutation rate to zero when building is on). A
   pair gains a component only by purchase and loses one at rate λ.
   Observers, by contrast, vary freely at birth (probability 0.002 up or
   down), and a share 0.001 of birth work switches between solitary and
   zero-bit pair. In the preliminary family (`paired`, `split`) hosts vary
   at birth and nothing is purchased.
7. A seed. Because the dividend of a zero-bit pair is zero, the main runs
   start with one-bit pairs already present.

**What arose from the dynamics.** The climb itself and where it stops; the
coexistence of every class from zero bits up; the fall of the mean as the
greatest capacity rises; the excess of component losses over additions.

**Findings.**

- M5.1 (recorded, simulated). Main condition (S = 620, B = 2/s = 15.5, 16
  runs). Every run reached 12 predictive bits. A class counts as sustained
  if its density is at least 0.5 in at least 540 of the final 600 samples:
  15 runs sustained 11 bits and one sustained 12. Zero-bit pairs cleared
  the cutoff in 99.6% of late samples. Mean useful power 53.34.
- M5.2 (recorded, derived). Entry rule. With a deepest established pair at
  h and no observer above it, the next bit invades iff P > h + 4. The
  greatest matched depth is the largest n with S > (n+3)(2n+3) and
  B > n+3. At the reference values depth 12 passes (620 > 405, 15.5 > 15)
  and depth 13 fails the second test. Checked over 960 parameter
  combinations. The square root of S/2 applies only before the second
  limit binds, and "is a scaling across supply levels. The time trace bends
  toward a ceiling."
- M5.3 (recorded, derived). Where the benefit comes from. A matched pair
  earns the same gross payoff at every depth. "The marginal fitness benefit
  of going deeper must therefore come from a change in interception." This
  is loss avoidance. The external flow is fixed throughout.
- M5.4 (recorded, simulated). **The reinvestment-removal test and its
  neighbours**, all at S = 620, B = 15.5. Median sustained depth (range)
  and mean useful power:

  | Change from the main model | Runs | Sustained depth | Useful power |
  | --- | ---: | ---: | ---: |
  | none | 16 | 11 (11–12) | 53.34 |
  | purchases disabled (η = 0) | 8 | 1 (1) | 19.90 |
  | both parts capped at one bit | 6 | 1 (1) | 19.88 |
  | receiver information removed | 8 | 0 (0) | 16.51 |
  | observers always succeed | 8 | 0 (0) | 16.51 |
  | observers removed | 8 | 0 (0) | 77.17 |
  | observer memory frozen at zero | 8 | 5 (5) | 75.14 |
  | half the encounters mixed at random | 6 | 0 (0–4) | 16.57 |
  | purchases funded from all earnings, same amount | 8 | 11 (11) | 53.29 |
  | same, starting from zero bits | 8 | 11 (11–12) | 53.32 |
  | time step halved | 6 | 11 (11–12) | 53.43 |
  | population scale halved | 6 | 11 (11–12) | 53.55 |
  | depth cap raised from 20 to 32 | 6 | 11 (11) | 53.33 |
  | purchases and losses both slowed | 6 | 11 (11–12) | 53.73 |

  These rows agree with `all_cases.csv` (checked for this inventory).
- M5.5 (recorded). **Why disabling purchases stops the climb.** The
  writeup: "when purchases stop, the main model has no route to a new
  depth. This explains the one-bit outcome by construction." Removing
  reinvestment here also removes the only source of upward variation.
- M5.6 (recorded). **Funding from prediction is not needed.** When any pair
  may spend the same fraction of its whole construction income, "every run
  reached twelve even from a zero-bit start". The prediction-only rule
  differs only in needing a seed. The writeup's heading for this is
  "funding and selection do different jobs".
- M5.7 (my reading of `all_cases.csv`, with one-seed reruns here). **With
  variation supplied at birth, the same ceiling is reached with no
  purchases at all.** The preliminary conditions give: `paired` (hosts vary
  at birth in both parts together, no purchases, 16 runs) sustained depth
  12 in every run, power 55.93, zero upgrades recorded; `split` (parts vary
  independently at birth, 12 runs) 12 (11–12), power 53.35; `build` (joint
  purchases, no birth variation, 16 runs) 12; `build_off` (the same with
  η = 0, 8 runs) 1; `build_low` (η five times smaller, 8 runs) 12, with
  the median time to reach 12 bits rising from 191 to 369.5. So the
  ceiling is set by the entry rule M5.2, and reinvestment matters only as
  one of several ways for a variant to appear. The writeup does not state
  this comparison; it describes these runs as preliminary.
- M5.8 (my reading of `all_cases.csv`, with one-seed reruns here). **The
  ablation of forecasting with variation preserved exists only in the
  preliminary family.** `blind` (hosts still vary at birth; the receiver's
  information is removed, so success is 2^−n) sustained depth 0 in all 8
  runs, power 16.51, against 12 in all 16 `paired` runs. In the main family
  the corresponding control (`parts_blind`) also sets the dividend to
  zero, so it removes the advantage of forecasting and the variation
  together (zero upgrades recorded).
- M5.9 (recorded, simulated). Losses exceed gains. In every main run
  existing pairs lost more components than they bought: on average 470,610
  lost against 402,336 added. "Selection and copying can spread a
  successful configuration even when existing pairs lose more parts than
  they gain."
- M5.10 (recorded, simulated and derived). The greatest capacity and the
  mean separate. Raising S from 120 to 2,480 at the same B raised the
  sustained depth from 5 to 12 and lowered the mean over all hosts from
  2.67 to 1.05 bits (6.17 among pairs alone). At S = 3,120 and B = 19.5:
  depth 16, mean 1.79. Derived: mean = h(h+3)/X, and once B limits the
  depth, more supply only enlarges X.
- M5.11 (recorded). **A different ecology rewards simplicity.** With
  observers removed, zero-bit cooperation earns 77.17 units of useful
  power, more than the arms race's 53.34. With observers frozen at zero
  memory, depth 5 is sustained at 75.14. Each imposed step of depth adds
  (B − 2)/4 = 3.375 to useful power, from 16.5 to 57, relative to a
  community in which observers are present.
- M5.12 (recorded, derived). Persistence of the simplest types. For the
  matched system at the reference values, with no conversions, losses,
  switching or mutation, every class from zero through twelve stays bounded
  away from zero and time averages converge to the resident values (a
  Lyapunov argument). "It establishes persistence after assembly. Arrival
  from a one-bit population is a separate numerical result."
- M5.13 (recorded, calculated in a frozen environment). Stepping back. A
  matched six-bit pair that shortens its signal first runs a deficit of
  0.5, one that shortens its receiver first a deficit of 6.25, one that
  shortens both breaks even. Share of expected surviving descendants whose
  ancestry has visited a lower matched state by time 100: 8.95% when parts
  change separately, 17.58% under neutral growth with the same moves,
  45.69% when parts change together. "The same mismatches impede ascent,
  so this penalty alone gives no direction to evolution."
- M5.14 (recorded). Partner mixing. If half of encounters draw a partner at
  random, four of six runs stayed at depth zero and two reached four: rare
  new classes cannot find partners.
- M5.15 (recorded). The original coordination sweep in `original/`
  reproduced its two proposed limits to within about 2% (ratios 0.99 to
  1.02 over 13 settings). That file is the two-ceiling version; the
  three-ceiling version behind P04 is the one in `legacy/coord.c`.

**How checked, and verdict.** By the package's own author: an accounting
audit of all 356 runs and 427,556 sampled states (`audit.txt`: "stock,
population, work and frontier checks passed"); 960 threshold and balance
checks of the entry rule; a numerical check of the derivative in the
coexistence proof; numerical controls on time step, population scale and
cap. **No independent audit and no review verdict for this package is in
the archive.** The research log stops before it, and A04 mentions it only
to say that its results "cannot supply the missing construction history".
Evidence: derived and simulated; internally checked; unreviewed.

**Self-checks run here.**

- `analysis.py`: pass (960 checks; output identical to `equilibrium.txt`).
- `coexistence.py`: pass (largest derivative error 4.6e-13; the stored
  file has 6.8e-13).
- `retention.py`: pass (output numerically identical to `retention.csv`).
- `check_traces.py` on the archived runs: not run, the run CSVs are absent.
- `experiments.py --quick` (compiles `assembly.cpp`, one seed per case),
  for `parts`, `parts_off`, `parts_alone`, `parts_origin`, then `paired`,
  `blind`, `build`, `build_off`, `parts_blind`, `parts_general`,
  `fixed_observer`, `no_observer`: ran (about 5 s each batch). Sustained
  depths 11, 1, 0, 11, 12, 0, 12, 1, 0, 11, 5, 1 and powers 53.33, 19.89,
  77.17, 53.37, 56.02, 16.51, 56.02, 19.92, 16.51, 53.20, 75.96, 77.17,
  each inside the range the summary table gives for its condition.
  `check_traces.py` on these fresh runs: pass. This is one seed per case on
  a different compiler and is a consistency check, not a replication.
- `original/coord_sweep.py` (minutes) and the full 356 runs: not run.

**What it does not show** (first four recorded, last two my reading).

- A new source of work. "The source of work stays external throughout."
- Any physical device. "It assumes the gate and its operating budget, and
  supplies no microscopic heat-engine protocol."
- Open-ended increase. The climb ends at a derived ceiling; "there is no
  conclusion here about an unlimited travelling wave".
- Generality. "The parameter sets are exploratory. The model gives no
  estimate of how common this ecology is in nature."
- That removing reinvestment stops accumulation when variation is held
  fixed (M5.5, M5.7).
- Where the sequence of opportunities comes from (item 3 above).

**Standard and scope.** Existence, heredity assumed. Not
self-organisation: agents, success rule and unlimited identical rungs are
supplied, and the reinvestment rule is defined by the predictive measure.

**Overlap.** P04 (successor model with derived entry rule and a
coexistence proof; different price scale). X04 is narrowed: without
observers depth is 0, but against observers frozen at zero memory depth 5
is sustained. K07 and K08: M5.9 is an instance of a rising population
frontier with a negative within-lineage balance (my reading). K06: an
instance of the "access" branch being absent (fixed external flow). None
with I001.

---

## M6. Thesis note: bounds linking information to work

`02_Models/06_Thesis/`

**What it is.** A four-page note and `harvest_checks.py`. It is a longer
version of `legacy/notes/predictive_information_thesis.pdf` (two pages).
Its first page is a statement of hypothesis from the earlier workstream and
is not inventoried. Pages 2 to 4 contain derivations, which are.

**Question, in current terms.** Leaves 1.1, 1.2 and 3.1: what bounds tie
predictive information to work, and what happens to the return on a fixed
task as the information budget grows?

**Model and what was set by hand.** No dynamical model. Two worked
examples with chosen numbers.

**Findings.**

- M6.1 (recorded, derived; standard in the literature). Correlation as the
  fuel. For additive energies, F(M, X) = F(M) + F(X) + kT ln 2 · I(M; X).
  With one bath, cyclic control, no interaction energy at the endpoints and
  no other work source, mean work out per extraction is at most
  kT ln 2 · I(M; X). Preparation and memory costs are outside the bound.
- M6.2 (recorded, derived; standard). A cue that points to fuel. To reach
  expected payoff g from a separate source, a controller acting through a
  retained state M needs I(X; M) ≥ I(X; A) ≥ R_X(g), the rate–distortion
  function for that payoff. R_X(g) is positive above the best uninformed
  payoff. "The fuel sets the energy scale."
- M6.3 (recorded; standard). In Kelly's ideal horse race the gain in
  expected log growth from a cue equals I(X; S). "This is a linear special
  case."
- M6.4 (recorded, derived). On a fixed task, with free mixing of decision
  rules, the best expected return V(r) under a mutual-information budget r
  is concave. With a convex cost the net return is concave, so once it has
  stopped rising no larger budget recovers it. The note limits this: "the
  conclusion concerns optimal expected payoffs. A particular sequence of
  physical designs can have jumps or increasing returns." M7 adds that a
  hard limit on the number of record states is a different constraint, and
  that a mixture may need more states than either design.
- M6.5 (recorded). Worked example: one of two locations holds 100 units, a
  bit costs 25. Going from 75% to 90% accuracy raises information from
  0.189 to 0.531 bits and net work from 70.28 to 76.72. The optimum is at
  accuracy 16/17, 0.677 bits.
- M6.6 (recorded, derived and checked). For controllers that store the
  last k symbols and are mixed in fixed proportions under a mean-depth
  budget, the best harvest bound is the least concave majorant of W(k)
  (the "stretched string"). Linear programmes agree to 1e-12 over four
  signals and 81 budgets each.
- M6.7 (recorded). Window length is not the information budget. For a
  signal that copies its value from four steps back with 90% fidelity, a
  window of depth four earns 0.531 bits and a window of depth one earns
  zero; an encoder that could read the whole history and keep only the
  fourth symbol back would use one bit and earn the full 0.531. "A
  streaming device would have to provide or pay for the delay."

**How checked, and verdict.** Derived; M6.6 checked by linear programming
in the script. No audit, no review.

**Self-checks run here.** `harvest_checks.py`: pass (0.6 s; 324 linear
programme comparisons, largest error 7.9e-16).

**What it does not show.** Anything about dynamics, origin or accumulation.

**Standard and scope.** Not a model result. Derivations that hold under
their stated assumptions.

**Overlap.** The programme states M6.1, M6.2 and M6.4 in words (leaves 1.2
and 3.1) but no ledger entry records them with their conditions. M6.4's
limits bear on literature alert C3. None with I001.

---

## M7. Prediction limits: reach from one law of motion, first records, limits

`02_Models/07_Prediction_limits/`

**What it is.** A sixteen-page note, one script (`prediction_limits.py`)
and its stored output (`results/validation.txt`). This material is not in
`legacy/`. It contains several separate constructions, inventoried
separately below.

**Question, in current terms.** Leaves 4 and 4.2 (what an extra bit of
record predicts, and why a general record might pay), 3.1 (shared
regularities as a source of graded opportunities), 2.1 and 2.2 (a first
record and a first paying record), and 5 (limits).

### M7a. The reach ladder

**The model.** A particle starts at zero one time unit before observation
and moves at a constant velocity U, uniform on [0, 1]. The observer sees
its position once, keeps one of 2^b states, and only afterwards learns
which future time t in 1..N matters. A catch succeeds if the forecast is
within half a length unit of the position (t+1)U. In the competition
version each time t carries a supply s_t of work per unit time; a correct
forecast gives access to it; types differ in b and compete for the same
supplies; a type's cost is m0 + c·b.

**What was set by hand.**

1. The world: one hidden variable, a known law of motion, a perfect and
   free sensor, a shared clock, a fixed tolerance, and the rule that the
   question arrives after the record is written.
2. The set of opportunities: N = 255 discrete future times, **and a supply
   at every one of them**, s_t proportional to (t+1)^−α with α chosen (0,
   1, 1.5, 2) and total S chosen (20, 100). The note says so: "a power law
   for payoff would require a separate assumption about how many
   opportunities are supplied".
3. The rule that a correct forecast gates fuel, the sharing rule
   F_t = s_t / (1 + load), and growth proportional to surplus. "The
   ecological sharing rule, ability to intercept the object and linear costs
   are assumptions."
4. The types: integer capacities b = 0..8 with heritable capacity, each
   assumed to use the optimal encoder. Costs m0 = 1.1 and c = 1.
5. The order of introduction: the blind type first, then each further bit
   only if its growth when rare is positive, re-equilibrating each time.
   "Introduction order is imposed."

**What was derived, not assigned.**

1. The success of a b-bit record at every horizon, p_bt = min(1, 2^b/d_t)
   with d_t = t+1, with a proof that one encoder (equal bins, predict the
   midpoint) is optimal at every horizon at once and that randomisation
   cannot beat it.
2. Hence the shape of the ladder: a b-bit record guarantees every time up
   to 2^b − 1, so "every extra bit ... roughly doubles the time over which
   the same estimate works. No one has assigned a different skill to each
   rung." Under a different law (position doubles each step) the same proof
   gives one further time per bit.
3. The community at equilibrium, as the maximiser of a concave potential.
4. The growth rule rewards catches. The number of bits enters the dynamics
   only as a cost. Reach is computed afterwards by the observer.

So the grading of the rungs comes from the law of motion, and the reward
on each rung is prescribed. How far a community climbs is decided by the
prescribed supply profile (M7.5).

**Findings.**

- M7.1 (recorded, derived). Extent and reach. With L the extent covered to
  a fixed standard and B the bits of retained capacity, reach is L/B. An
  upgrade of ΔB bits raises reach exactly when ΔL/ΔB > L/B. "Invasion tests
  the extra work against the extra costs. It does not test this
  inequality." Counterexample: one bit that settles eight sites plus an
  independent bit that settles a ninth raises joint predictive information
  from one to two bits and coverage from eight to nine, and lowers reach
  from 8 to 4.5.
- M7.2 (recorded, derived). A bound on reuse. For targets Y_1..Y_n with
  total correlation C(Y), the sum of I(M; Y_i) is at most B + C(Y). If each
  counted target needs δ bits, L·δ ≤ B + C(Y). "Independent targets limit
  this form of reuse. Shared structure can lift the bound." The summed
  information "cannot be substituted for joint information in a work
  bound".
- M7.3 (recorded, derived). Constant velocity: extent L_b = min(N, 2^b − 1),
  and guaranteeing all times through L takes exactly ⌈log2(L+1)⌉ bits.
  Doubling law: L_b = min(N, b). If d_t grows as t^ν the bits needed grow
  as ν·log2 L; exponential growth of d_t needs bits linear in L.
- M7.4 (recorded, derived). Knowing can outrun doing. "A single record can
  answer questions about all 255 times even if only one catch is offered
  ... the total return is limited to that one catch."
- M7.5 (recorded, simulated). Communities at m0 = 1.1, c = 1. With α = 1.5:
  at S = 20 the surviving records are 1 to 3 bits, median 2, extent 7,
  reach 2.33, flow captured 12.75; at S = 100 they are 1 to 6 bits, median
  2, extent 63, reach 10.5, flow captured 91.64. At S = 100 the largest
  surviving record for α = 0, 1, 1.5, 2 is 8, 7, 6, 2 bits (reach 31.875,
  18.14, 10.5, 1.5). With equal supply at all horizons only the 8-bit type
  survives. "The results depend on the supply profile." The last positive
  gains when rare are 0.0427 (S = 20) and 0.0211 (S = 100).
- M7.6 (recorded, derived and simulated). Entry of the first bit. If the
  cue is replaced by an unrelated value with probability 1 − f, the first
  bit's growth at any blind equilibrium is f·m0 − c, whatever the supply
  profile. At m0 = 1.1, c = 1 it enters only if f > 10/11. At f = 0.95 the
  first gain is +0.045 and the sequence reaches six bits. At f = 0.90 it is
  −0.01 and entry is blocked, yet if all types are introduced the survivors
  are 0 and 2 through 6. "Showing that a capability can last leaves its
  origin unexplained." A third instance of X02.
- M7.7 (recorded, derived). **Shared against independent structure, every
  single forecast held identical.** Give the observer the whole vector of
  255 speeds before encoding. If all are the same speed, 64 messages
  guarantee 63 times. If they are independent, guaranteeing the first L
  times needs (L+1)! messages, so 64 messages guarantee three. The ratio of
  reliable coverage per bit is 21.
- M7.8 (recorded, derived and evaluated). In the independent world, at
  S = 100 and α = 1.5, the best gross return of any b-bit record exceeds
  the blind type's by at most 0.290 + 0.347·b, which is below the cost b
  for every b ≥ 1. "No record of any size can invade at cost one per bit."
  With a shared speed one bit has net growth +0.100. The signs hold for the
  other four supply choices.
- M7.9 (recorded, derived). Timing control. "If the query is announced
  before encoding, the independent observer can encode just U_t. Both
  worlds then attain the same catch probabilities. The advantage of sharing
  appears when one record must serve several possible future uses."

**How checked.** Proofs in the note. The forecast law is checked by
sampling 100,000 inputs at five capacities and six horizons (tolerance
0.007). Equilibria: the script asserts zero growth for residents,
non-positive growth for excluded types and the energy balance, and for the
main cases that stepwise introduction and all-types-at-once give the same
community. The independent-world bound is cross-checked by a second
inequality. All of this is the author's own script. **No independent audit
and no review of this package is in the archive.** Evidence: derived and
simulated; unreviewed.

**What M7a does not show** (recorded unless marked).

- A fixed and finite set of tasks: "page 4 has a fixed set of tasks.
  Nothing here proves indefinite expansion, a universal speed or a
  square-root law in power." Eight bits exhaust the ladder.
- No waiting time or route for a new type: "these equilibria give no
  waiting time for a new variant to appear."
- "This result assumes a sufficiently precise sensor, a known rule, a clock
  and a fixed tolerance. Sensing cost or process noise can end the gain."
- Reach is measured by a definition written in the same note as the
  results, not fixed beforehand (my reading).
- Exploitation does not create the next opportunity. Earlier types deplete
  the near horizons, which is what makes a further bit pay (the invasion
  test uses the depleted returns), but the far supplies were put there
  from the start (my reading).

### M7b. A first record without a designer (thermal switch)

- M7.10 (recorded, derived). A two-state thermal switch M coupled with
  energy −J·X·M to an external telegraph signal X that flips at rate r,
  with rates obeying detailed balance for fixed X, has stationary
  correlation C = γ·tanh(J/kT)/(γ + 2r) and holds
  I(M_t; X_{t+τ}) = 1 − h2((1 − C·e^(−2rτ))/2) bits about the signal a time
  τ ahead. The drive supplies 2rJC in power. "Any finite positive coupling
  and finite delay give some prediction ... The switch has a record before
  we give it a use."
- M7.11 (recorded; illustration with assumed prices). At J = kT, r = 1,
  γ = 4, τ = 0.25 the switch is right with probability 0.654 and holds
  0.0695 bits. Given an assumed port that pays 20 kT for a correct choice
  once per second and assumed costs of 12.5155 kT per second, the surplus
  is 0.564 kT per second; a blind choice earns 10 gross. "The port and
  costs are illustrative assumptions." The script gives the interval of
  coupling over which this is positive: J/kT from 0.471 to 1.851.

Checked in the script against the four-state generator and the energy
balance for 21 parameter sets. Derived; unreviewed.

### M7c. A first paying record (two-bath spring chain)

**The model.** A chain of n overdamped coordinates with fixed ends in a hot
bath. A Gaussian meter writes at a colder temperature, waits a delay τ,
then a trap is shifted according to the meter. Sensing weights a and
acting weights b are free. Set by hand: selective freezing, reversible
ramps, controlled access to coordinates, the cycle and its clock. No
agents or heredity.

- M7.12 (recorded, derived). Net work per cycle, in units of kT_hot:
  f(a, b) = bᵀRa − |b|²/2 + (θ/2)·ln(1 − |a|²), with θ = T_cold/T_hot and R
  the diagonal matrix of each mode's autocorrelation over the delay.
- M7.13 (recorded, derived). Entry threshold. With q_j the squared delayed
  autocorrelation of mode j, positive work is impossible if q_1 ≤ θ and
  possible by a weak measurement of the slowest mode if q_1 > θ. The best
  information per mode is r_j = ½·[log2(q_j/θ)]+, and a mode pays iff
  2λ_jτ < ln(T_hot/T_cold). "This is a threshold for a useful correlation
  in this engine, with no universal minimum number of bits."
- M7.14 (recorded, simulated). 32 sites, θ = 1/2. Delays 1, 4, 16, 64 leave
  6, 3, 1, 0 profitable modes (net 0.207, 0.084, 0.023, 0). A device that
  senses and acts at one site with coupling 0.1 gains at 22 of 32
  placements; the best gains 0.00114 kT_hot per cycle. "A small
  construction overhead could erase the entire local gain." With ramps
  replaced by m equilibrated steps: no placement pays at 4 steps, 12 pay at
  8, all 22 at 64.
- M7.15 (recorded, derived and simulated). Letting a and b follow the
  gradient of f: zero is a fixed point; a mode grows from zero exactly when
  q_j > θ; "changing only the sensor or only the actuator from zero loses
  work. A joint change can grow." From 64 random small starts all lost work
  at first and all ended within 1e-7 of the single-meter optimum 0.059882;
  with equal bath temperatures the limiting work is zero. Only the slowest
  mode survives. "Initial losses need a reserve ... Assembly of the
  apparatus remains open." The gradient rule is imposed: the script calls
  it "a payoff gradient. It does not simulate the spontaneous assembly of
  the physical control apparatus."

What M7c does not show (recorded): "clock, barrier and construction costs
are outside f. This is work per cycle. The quasistatic limit does not
establish positive power."

### M7d. Limits, readable storage, compression, establishment

- M7.16 (recorded, derived). Entropy does not require prediction: n
  independent bits flipping at rate λ reach maximum entropy with no
  relation to anything external. Conversely a usable prediction needs joint
  structure: the deficit of the joint entropy of record and environment
  from its uniform maximum is at least I(M; Y).
- M7.17 (recorded). A register can stay at maximum entropy while its
  information about what was written decays: I(X; M_t)/n = 1 −
  h2((1 − e^(−2λt))/2), which is 0.100 after one correlation time.
- M7.18 (recorded). Holding a record for one year with escape probability
  below 1e-6 at an attempt rate of 1e9 per second needs a barrier of
  51.8 kT. "This is a barrier height ... It gives no universal maintenance
  price or bit per atom rule." Agrees with X06.
- M7.19 (recorded; standard). I(P; Y) − I(M; Y) equals the expected
  relative entropy between the futures predicted from the full past and
  from the record, so histories with the same future law can be merged at
  no loss (causal states). For a lattice with finite-range interactions a
  boundary layer D screens a core from the exterior:
  I(C, D; E) = I(D; E) ≤ |D|·log2 d. "The static boundary result places no
  such cap on the cumulative information sent over time."
- M7.20 (recorded, derived). Establishment. If candidate variants arrive at
  rate μ and each has birth rate β and death rate δ while rare, the
  probability that at least one eventually surviving founder arrives by
  time T is 1 − exp[−μT(1 − δ/β)+]. "It does not derive μ."
- M7.21 (recorded numbers). A one-metre horizon corresponds to 1.74e70
  bits; an ideal photon gas of one joule in a one-metre cavity to 3.31e19
  bits. "The horizon area alone gives no ordering of systems by predictive
  reach."
- M7.22 (recorded, proposed and not run). "The missing experiment": let a
  first population modify the predictability of a later resource; replay
  its output with timing randomised while preserving input power, marginal
  amounts and costs; measure the best simpler competitor's return and the
  reach of successful new types.

**Self-checks run here (whole package).** `prediction_limits.py`: pass
(2.1 s). Its output matches `results/validation.txt` except in the last
two or three digits of seven floating-point lines.

**Standard and scope.** M7a: existence, heredity assumed, with the shape
of the opportunity sequence derived and its rewards prescribed. M7b:
derivation, physics alone; the predictive information is real, the use is
an assumed port. M7c: existence for a designed cycle, physics alone, no
heredity; the adaptation rule is imposed. None claims self-organisation.

**Overlap.** M7.10 gives a physical instance of K03 and of what I001
measured: a driven two-state system holds predictive information about a
Markov drive at the level the drive's own statistics pass on, before any
use. It has a closed form and so could serve as a test case with a known
answer for `lib/`. M7.13 and M7.15 bear on K06 and leaf 2.2. M7.18 agrees
with X06. M7.6 is a further instance of X02. Nothing in the ledgers records
M7a.

---

# Assignments

Each assignment was set against a superseded programme edition. Only what
each found is recorded. In the archive's process an independent
investigator wrote a memo, and a coordinator reviewed it; the research log
records joint review verdicts for assignments 01 and 02 only.

## A01. Cues: how much information a work target needs

`03_Assignments/01_Cues/`

**What it is.** Two independent memos: 01a, a calculation on a published
model engine (PDF and a check script); 01b, a reading of a published
experiment on E. coli (markdown). Also `predictive_reach_companion`, a
document on research method. Its headings were read; it contains no
findings and is not inventoried.

**Question, in current terms.** Leaves 1.1 and 1.2: can a system with less
predictive information capture as much work?

### 01a. The model engine

**Model and what was set by hand.** A one-dimensional run-and-tumble
particle in a movable harmonic trap, from Garcia-Millan et al. (2025) and
Schüttler et al. (2025). One noisy reading of the propulsion direction
(noise standard deviation half the propulsion speed); the controller then
commits to a whole trap path; deadline ten persistence times; relaxation
rate times persistence time equal to 2; no thermal diffusion; free final
trap position; no second reading. All chosen by the investigator within
the published model. A designed controller. No agents, heredity or
selection.

**Findings.**

- A01.1 (recorded, derived). For any record with posterior mean m of the
  initial direction, the best mean work is K·E[m²] in units of
  E0 = γω²τ, with K = 1/9 + (1 − e^−20)/8 = 0.236111, attained by an
  explicit path.
- A01.2 (recorded, derived). With I bits about the future propulsion path,
  E[m²] is at most [g⁻¹(I)]², where g(x) = 1 − h2((1 − x)/2). A randomised
  direction label attains this up to the budget of the sign of the reading.
  My reading: together A01.1 and A01.2 give a closed-form curve of greatest
  gross work against information for this engine, exact up to 0.843 bits
  and an upper bound above it.
- A01.3 (recorded). The table, per stroke:

  | Record and use | Bits | Work / E0 |
  | --- | ---: | ---: |
  | no forecast, hold still | 0 | 0 |
  | full reading used as published | 0.912822 | 0.177083 |
  | least record that matches that | 0.645421 | 0.177083 |
  | sign of the reading, calibrated | 0.843385 | 0.215114 |
  | full reading, calibrated | 0.912822 | 0.219915 |

  The calibrated sign earns 21.5% more than the published rule and 97.8% of
  the sensor's optimum. The best controller with no information earns zero.
- A01.4 (recorded, derived). Two kinds of gain. Over a blind controller the
  gain is access (zero against positive). Over the published rule it is
  mostly lower dissipation: at equal mean mechanical input the sign rule
  earns 20.3% more. Active input per stroke is 3.3 to 3.6 E0, of which at
  most 0.22 is exported.
- A01.5 (recorded, derived). Delay. If the first move is delayed by d
  persistence times with no new reading, the sign's budget reaches the
  original target only up to d = 0.39555 and the full reading up to
  0.42105. At d = 0.40 the target needs 0.850229 bits.
- A01.6 (recorded). If the trap must return to its origin, even exact
  knowledge of direction yields at most 0.172983, below the target.

**How checked, and verdict.** Derived, with deterministic quadrature and
no simulation. Independently recalculated at review. Review verdict (log,
"01a"): "the direction alone beats the published noisy rule after
calibration. The full predictive content of the reading is necessary to
attain this sensor's best possible mean work. Both conclusions hold within
the specified model." Derived, independently audited, reviewed.

**Self-check run here.** `assignment_01a_check.py`: pass; reproduces the
table, the delayed returns and both crossings.

**What it does not show** (recorded). "Device overheads remain unpriced":
sensing, actuation, preparation, reset and construction are outside the
return. No apparatus delay was measured. Net output across cycles is
unknown. The review: "a physical claim needs the actual delay, reset
conditions and net output across cycles."

**Standard and scope.** Existence for leaves 1.1 and 1.2 in a designed
device. Physics alone, with sensor, memory and actuator supplied.

### 01b. The living population

**What it is.** A reading of Cremer et al. (2019): E. coli spreading
through soft agar on glycerol, following a gradient of aspartate that the
colony's own uptake creates.

- A01.7 (recorded, from the source as read by the investigator). Guided
  fronts moved at about 3.2 mm/h, unguided ones at about 0.9 mm/h; a
  separate unguided baseline moved at 0.62 mm/h against 0.594 predicted by
  2√(Dλ). The investigator estimated a fivefold population difference at 15
  hours from a figure.
- A01.8 (recorded; the investigator's claim, **narrowed at review**). The
  memo concluded that gradient sensing is required for the guided rate of
  capture, and that with unlimited time on a closed plate waiting captures
  the same total. The review verdict (log, "01b"): "the tested populations
  gained an expansion advantage from the cue. How much prediction is
  necessary for either power or total work remains open." Its reasons: no
  zero-information baseline was established (the receptor mutant keeps
  other sensors); not every rival without gradient sensing reduces to the
  diffusion-and-growth model; front speed and population at an
  observer-chosen time are not captured work; the figure of 0.004 bits per
  second is carried over from a different regime, and the claimed 2.4-fold
  margin "remains unverified".
- A01.9 (recorded, joint review "01r"). The population writes the cue it
  reads: the gradient "marks where the population has been". "Its creation
  supplies no additional energy to the community." "As long as supply
  lasts, a population could keep renewing a cue with the same ability to
  read it. An increase in predictive capability requires a further
  explanation." "Neither investigation demonstrates self-financing or a
  rising predictive frontier."

**Standing.** A01.7 and A01.8 are a reading of the literature and belong
in `literature/` under its rules, not in the result ledgers. A01.9 is a
recorded review conclusion.

**Overlap.** The programme already cites Cremer et al. (2019) under leaf
3.2 and decision D004. Literature alert A3 holds another derived curve of
return against bits. A01.9 is an example of "persistence without
expansion" (leaf 6.4). None with K or P entries. I001's finding that the
depleted medium carries information is the same kind of observation as
A01.9, measured where A01.9 is only described.

---

## A02. Optics: does using a forecast change the value of a better one?

`03_Assignments/02_Optics/`

**What it is.** Two independent memos (02a, 02b) adapting one published
proposal for extracting work from light (Opatrný, Misra and Kurizki 2021),
their check scripts and outputs, a coordinator's review with added notes,
and a coordinator's independent calculation.

**Question, in current terms.** Leaf 3.2: can the activity of one user of
a forecast raise the return to additional predictive information for a
later user?

**Model and what was set by hand.** Everything: the two receivers in
series, the input alphabets, taps, delays, actuator limits, information
budgets, and the comparison of three histories (earlier device idle; acts
with matched random commands; acts on its forecast). The forecast concerns
light already in flight. Designed devices. No agents, heredity or
selection; "no part of the system can acquire, inherit or lose a
capability".

**Findings.**

- A02.1 (recorded, derived with bounds; 02a). Pulses of strength 1 or 3
  with random sign, actuator limit 0.6. Best gross work at the second
  receiver per pulse with one bit and with two bits: 2.0400 and 2.0400
  (first receiver idle); 2.0400–2.0404 and 2.0500 (random sign);
  1.3200–1.3208 and 1.3400 (informed sign). The extra return to the second
  bit is 0, 0.0096–0.0100 and 0.0192–0.0200. It rises by at least 0.00925
  against the random history, with a bound covering every randomised
  one-bit strategy. A finite-optics version leaves at least 0.00645.
- A02.2 (recorded; 02a). Both later returns fall (the two-bit return by
  0.71). The effect vanishes for an actuator limit of 0.5 or less and
  reverses by more than 0.045 at a limit of 2. Plain attenuation to the
  same incident energy gives zero gap.
- A02.3 (recorded, derived; 02b). A two-path interferometer, two against
  four bits at one output. Extra return 0.4000 (idle), 0.4308 (matched
  random commands), 0.4507 (forecast used): 4.61% more than after random
  commands. Both later returns fall.
- A02.4 (recorded; 02b). The effect reverses once the receiver can collect
  12.2% of the other output (against random commands) or 19.1% (against
  idle). It holds only within about 30.6° of perfect interference.
- A02.5 (recorded; 02b). A passive attenuator with a fixed phase delay
  reproduces the same downstream distribution of light while discarding
  energy. "Seeing the downstream advantage alone cannot tell us whether a
  predictor earned work upstream."
- A02.6 (recorded; joint review "02r"). "A system can change the value of a
  better forecast without changing what any system is able to predict."
  "The gap widened because the less informed receiver lost more ... The
  models give a physical example of the incentive to avoid a loss. Neither
  demonstrates a new source of work for the later receiver." Neither study
  priced construction or upkeep, and each device kept its own earnings, "so
  the first could never pay for building the second". "They count as two
  calculations in one family, with no experimental test."

**How checked, and verdict.** Derived, with rigorous bounds on the
lower-budget rival in 02a and a rate–distortion optimum in 02b. The
coordinator reran both programs, separately bounded the one-bit loss in 02a
and separately optimised the allocation in 02b. Verdict as A02.6. Derived,
independently audited, reviewed.

**Self-checks run here.** `assignment_02a_check.py`: pass.
`assignment_02b_check.py`: "all checks passed". `independent_audit.py`:
ran, reproduces the crossings at 0.12216 and 0.19130.

**What it does not show.** Any gain in absolute return for the better
predictor; any cost; any financing; any change in capability; any
recurrence.

**Standard and scope.** Existence, in designed devices, that exploitation
can raise the marginal value of information. Physics alone, everything
supplied.

**Overlap.** None in the ledgers. Bears on leaf 3.2 and on proposal N001.
None with I001.

---

## A03. Financing: what a forecast's surplus can pay for

`03_Assignments/03_Financing/`

**What it is.** A memo on one programmable radio receiver
(`materials/assignment_03_memo.md`), its exact calculation
(`receiver.py`), a separate Monte Carlo (`validate.py`), a coordinator's
independent calculation (`coordinator_check.py`), six result tables and a
coordinator's review PDF.

**Question, in current terms.** Leaves 1.4 and 2.2: does the work earned
through a forecast make a more informative configuration more likely to be
established and kept, compared with the same history in which that surplus
is removed?

**The model.** Each packet has a weak pilot and then a burst in one of two
equally likely phases, chosen by a source that never responds to the
receiver. The receiver latches a sign 40 microseconds before the burst; a
passive coupler sends the burst to a charging port if the sign matches and
to a dump if not. Six noisy pilot samples are available; each switchable
input can add, subtract or ignore one. The device holds one bit: the sign
of the signed sum. The store holds at most 40F (F the usable energy of one
hit). Every twelve packets a timer applies one random edit to one input,
held in a volatile register for twelve trial packets; the edit is saved
durably if the store can then pay the write cost (18.8F) and one more
packet, otherwise it reverts.

**What was set by hand.** The hardware and its spare inputs; the random
edit rule and the rollback rule ("the random edits and rollback rule are
mine"); the trial and service intervals; every price ("they are design
assumptions"); the noise level and its independence. Variation and durable
storage are supplied. There is one device: no reproduction, no heredity,
no population, no selection among copies.

**What was not set by hand.** The information score plays no part in what
happens. "None of these scores enters the circuit." The device receives
"no separate signal evaluating its answer. The signs matter through the
flow of energy." Persistence is decided by the energy balance. Among the
archive's models this is the one that satisfies the current rule 7.

**The comparison.** Two histories with the same packets, noise and
candidate edit. In one the founder keeps its surplus from the first twelve
packets. In the other a shunt sends any balance above the starting 18F to a
resistor (mean 1.398F removed). Both complete every trial.

**Findings.**

- A03.1 (recorded, exact and simulated). First edit. Both histories try a
  more informative setting (two agreeing inputs, 0.342 bits against the
  founder's 0.189) in 41.67% of cases. They save it in 25.37% (surplus
  kept) against 13.42% (shunted), and sustain it for 200 packets in 20.84%
  against 8.43%. Monte Carlo over 400,000 histories: 20.81% and 8.44%.
- A03.2 (recorded). The 12.40-point gain is 9.03 points where the write
  becomes affordable and 3.38 points where the larger balance survives
  early misses. The surplus also saves harmful edits: a subtracting input
  is written in 5.94% of its trials against 0.27%.
- A03.3 (recorded). **Matched investment: the work is fungible.** Remove
  the earned surplus and supply exactly the same amount from a separate
  donor: 20.84% is restored exactly. Give every device the same mean
  transfer instead: 20.62%. "A matched transfer alone could produce the
  result."
- A03.4 (recorded, derived). A blind rival. Any preset passive split with
  no forecast writes the better setting with probability at most 14.30%
  overall (20.04% even with its housekeeping waived), below the informed
  device's 20.84% of sustained cases. A static sign that avoids pilot
  costs: 8.12%. The bound holds for the same service load, edit rule and
  trial protocol and "cannot rule out a different receiver geometry".
- A03.5 (recorded). **Function, by disconnection.** Run both inputs at
  full cost but drive the switch from the first alone: conditional on the
  agreeing edit, the chance of saving it and running 200 packets falls from
  50.01% to 20.85%.
- A03.6 (recorded). **Matched opportunity: the next opportunity is
  unchanged.** "The first change leaves the next packet law untouched."
  The gross advantage of two inputs over one stays 0.07993F per packet in
  either history. So the comparison isolates financing; it does not test
  whether exploitation changes the value of a further forecast.
- A03.7 (recorded). **Affordable is not repaid.** The second input's extra
  expected return over 212 packets is 6.34F; setting it up and saving it
  costs 19.8F; payback would take about 662 packets. "The receiver can
  finance a change that fails to repay its extra cost over this interval."
- A03.8 (recorded; coordinator's check). Information and surplus part
  company. With 1 to 6 agreeing inputs the predictive information is
  0.189, 0.342, 0.467, 0.568, 0.650, 0.717 bits and the mean surplus per
  packet is 0.1000, 0.1299, 0.1287, 0.1113, 0.0843, 0.0508 F. Surplus peaks
  at two.
- A03.9 (recorded, exact and simulated). **Second edit: affordability
  erodes retention.** Among devices holding two inputs with enough reserve
  (20.06% of all starts), keeping or shunting only the new surplus:

  | Outcome | Kept | Shunted | Change |
  | --- | ---: | ---: | ---: |
  | sustain three agreeing inputs | 32.78% | 31.94% | +0.85 |
  | revert to two and sustain them | 4.62% | 9.51% | −4.89 |
  | sustain any gain over the founder | 37.40% | 41.45% | −4.04 |

  Monte Carlo: +0.843 ± 0.032 and −4.114 ± 0.072 points. "Making changes
  more affordable can also make a good predictor easier to lose." "An
  unaffordable change can protect the incumbent."
- A03.10 (recorded; independently checked by the coordinator). If a new
  setting is saved only when the trial also covered its own operating
  costs, the chance of keeping some improvement is 73.27% (kept) against
  73.89% (shunted): the penalty falls to 0.62 points. This assumes a free
  meter.
- A03.11 (recorded). Whole histories, shunting only at the first edit: two
  consecutive sustained improvements in 6.63% against 2.66%; any sustained
  gain in the second interval 37.56% against 39.07%; by the sixth interval
  2.97% against 2.99%.
- A03.12 (recorded). When the effect disappears. Give the trial 100 more
  packets before the save decision: 99.76% against 99.62%. Start with 24F:
  a difference of 0.25 points. A free write: below 1e-9. A store smaller
  than 19.5F blocks the write entirely. Ten per cent less output per hit:
  10.63% against zero.
- A03.13 (recorded). Controls on the information itself. With correlated
  noise between the two inputs the extra net return vanishes at a
  correlation of 0.28454; with identical noise "the circuit can still save
  two inputs more often, yet acquires zero extra information". If the
  missed output is recovered, the second input stops improving surplus at a
  recovered fraction of 0.37442; at full recovery "a 41.67% apparent
  advance survives removal of the predictive advantage, entirely from the
  proposal rule".
- A03.14 (recorded, derived). A reusable test. For paired histories with
  balances B (kept) and B0 (diverted) before saving, write cost W and least
  post-write reserve D, the gain in probability of sustaining the new
  configuration is Pr(B0 < W + D ≤ B). Integrated over all write prices it
  equals E[(B − D)+ − (B0 − D)+], at most E[B − B0].

**How checked, and verdict.** Exact propagation of the balance
distribution; an independent binomial calculation agreeing to 1e-11; a
separate Monte Carlo; the coordinator's independent replication of both
interventions and of the alternative acceptance rule. Coordinator's
review: "saving the proceeds helped a device keep a better predictor once
it had tried one"; "affording a change and recovering its cost are separate
tests"; "a matched energy transfer reproduces the financing effect. Giving
the trial 100 more packets to earn the write cost nearly erases the gap";
"being able to afford a change also makes it easier to overwrite a useful
setting". Open at review: "what would let a system keep earlier gains as it
becomes able to afford more changes? Here, we supplied both the hardware
and the decision rule." Derived, simulated, independently audited,
reviewed.

**Self-checks run here.** `receiver.py`: ran in scratch; regenerated
`results.json` agrees with the archived file to 7e-15 over 264 values.
`validate.py`: ran (2.5 s). `coordinator_check.py`: ran; reports the
payback figures above. All pass.

**What it does not show** (recorded). "The origin of the circuit, its
spare inputs and its ability to vary remain outside the explanation."
"These are calculated probabilities for a supplied machine." The prices
are assumptions. "No finite trial proves permanence." The opportunity for
the next increment is fixed, so any feedback from exploitation to
opportunity is untested.

**Standard and scope.** Existence, for establishment by financing, in a
designed device with supplied variation and storage. Physics alone in the
sense that no heredity is assumed; memory and variation are declared as
supplied. The observer's score is outside the dynamics. Not
self-organisation, because the device is designed.

**Overlap.** Narrows P05 (A03.7, A03.12). Agrees with K10's condition that
the return must stay with whoever paid, and adds that its origin does not
matter (A03.3). A03.5 is a second instance of the K12 template. A03.9 has
no counterpart in the ledgers. None with I001.

---

## A04. Ladder audit: what rose on the ladder

`03_Assignments/04_Ladder_audit/`

**What it is.** An independent audit of M2 and M3 (nested ladder, priced
ladder, relay): a seven-page report and a kit (`materials/`) that reruns
the three original scripts unchanged, recomputes their results by other
methods and adds controls. Seven unit tests.

**Question, in current terms.** Leaf 3.2 and leaf 0.1. In the relay, where
residents' activity changes the signal, did predictive information about
the environment accumulate, and compared with what?

**Model and what was set by hand.** As M2 and M3. The audit adds no
mechanism. Its controls are: (a) **frozen histories**, in which the signal
law is held exactly as it was after a given resident settled while
consumption, growth and the remaining introductions continue; (b) a
**common-task table**, in which every record length is scored on every
stage's signal; (c) a **transfer test**, in which a forecast table fitted at
one stage is used unchanged at another; (d) a **bypass**, in which depth 3
is offered before depth 2.

**Findings.**

- A04.1 (recorded, independently recomputed). The nested ladder's survivors
  are confirmed by enumerating all 64 possible resident sets. Total power
  used is 9.1 for all three orderings of the same six sources and the
  deepest survivor is the same. "Any trait opening these sources gives the
  same answer."
- A04.2 (recorded). **The priced ladder rewards the observer's score.**
  "The model grants the reversible work bound as yield and charges for a
  literal buffer. The information score enters growth directly. Removing
  the observer's calculation would change the dynamics." The same holds for
  the relay and, as A05 states of itself, for the trace model.
- A04.3 (recorded). The relay's rule "puts the newest opportunity just
  beyond the memory of the deepest resident". At A = 320 the extra symbol
  supplies 0.4258 bits where 0.0405 are needed (depth 2), 0.2154 where
  0.0767 are needed (depth 3), and 0.0116 where 0.1044 are needed (depth
  4). "The lag rule can provide the extra information, but cannot guarantee
  enough of it."
- A04.4 (recorded). **Common-task scoring.** Information about the next
  symbol, in bits, that an ideal reader of each record length gets on each
  stage's signal (A = 320):

  | Signal | 1 symbol | 2 symbols | 3 symbols | Whole past |
  | --- | ---: | ---: | ---: | ---: |
  | before consumers | 0.5310 | 0.5310 | 0.5310 | 0.5310 |
  | after depth 1 settles | 0.0405 | 0.4663 | 0.4663 | 0.4663 |
  | after depth 2 settles | 0.0767 | 0.1533 | 0.3688 | 0.3688 |
  | after depth 3 settles | 0.1044 | 0.2087 | 0.3131 | 0.3247 |

  The deepest resident's own score rises (0.0405, 0.1533, 0.3131) while
  what the whole past offers falls at every stage, as does past–future
  information (0.8920, 0.8763, 0.6727 bits; 0.5310 before consumers).
- A04.5 (recorded). **Each gain contains a loss.** Splitting each step into
  "lengthen the record on the old signal" and "let the signal change":
  step 1 to 2 is +0.4258 and −0.3129, net +0.1128; step 2 to 3 is +0.2154
  and −0.0557, net +0.1598. "Reversing the order changes the allocation."
- A04.6 (recorded). **Frozen histories: the simpler community predicts
  more.** What each community sustains at the end (A = 320):

  | Last change to the signal | Sustained record lengths | Best bits | Gross power |
  | --- | --- | ---: | ---: |
  | none (original signal) | 1 | 0.5310 | 168.92 |
  | after depth 1 | 2 | 0.4663 | 147.21 |
  | after depth 2 | 3 | 0.3688 | 115.01 |
  | feedback continues | 1, 2, 3 | 0.3131 | 59.56 |

  The report's headline: "the feedback made a longer memory worth keeping
  twice. A simpler population still predicted more when we stopped it from
  changing the signal further."
- A04.7 (recorded). **Separating a new opening from a changed ranking.**
  With the signal held after depth 1, depth 2 has exactly the same initial
  advantage as in the live relay, and once it settles depth 3 declines at
  −1/3; with feedback depth 3 grows at +0.6034. So the second opening is
  created by the feedback. But after depth 1 alone, depth 3 could already
  grow at +2.8374; what the settling of depth 2 changes is that depth 3 now
  beats depth 2. Bypass: depth 3 offered before depth 2 persists beside
  depth 1 at density 7.8193 holding only 0.0952 bits, and depths 2 and 4
  can then invade; adding depth 2 restores the three-type result. At A = 80
  the bypassed depth 3 persists only until depth 2 is added.
- A04.8 (recorded, derived). **A ceiling set by the untouched signal.** The
  next symbol's probability lies between 0.1 and 0.9 for every history, so
  no record can hold more than 0.531004 bits about it. Total density N and
  total gross yield P both satisfy N ≤ P ≤ A·0.531 − 1, and "one slot on
  the original signal attains both bounds". Along the live history gross
  power rises 11.96, 40.69, 59.56, always below the 168.92 of the untouched
  signal.
- A04.9 (recorded). Transfer test. A forecast table fitted when a record
  length first established, used unchanged: on the first resident's signal
  depths 2 and 3 score 0.3177 and 0.2496 bits; on the last, 0.2046 and
  0.3131. The ranking reverses. "The model supplies no learning rule."
- A04.10 (recorded). "None of these introductions is financed by a
  resident." "The researcher supplies every new design." "A single
  next-symbol score cannot tell us whether each bit of memory helps predict
  a wider range of events."

**How checked, and verdict.** Independent recomputation: stationary laws by
linear least squares over all binary histories; a second integrator
(backward differentiation in log densities) against the original; analytic
single-resource equilibria; source files verified by hash. The report's
own verdict: the rise "supports one part of the thesis. Exploiting a source
of work through prediction can make a better predictor profitable again",
by a rule whose origin is assumed; "if they disappear, the original ladder
still explains which available designs can persist." The report was
written "for joint review"; **no joint review verdict is recorded in the
archive.** Independently audited; not reviewed.

**Self-check run here.** `test_audit.py`: pass, 7 tests in 10.2 s (verifies
source hashes, reruns the three original scripts and compares every stored
number to 5e-8).

**What it does not show.** Why using a record would leave a readable trace
one step beyond it (the report's recommended next question, taken up in
A05); any cost of making, routing or renewing correlations; any financing;
any access to new work.

**Standard and scope.** As M3: existence, heredity assumed; rule 7 not
met.

**Overlap.** Supersedes the relay reading in M3. P01 to P03 (A04.1).
I001 measured that a self-organised medium holds as much as the pulses do;
A04.4 is the analogous observation that the capacity to predict lives in
the signal and falls as it is consumed.

---

## A05. Environmental traces: "marks and memory"

`03_Assignments/05_Environmental_traces/`

**What it is.** A seven-page report and a kit (`materials/`): the model
(`trace.py`), the study and a scan of 400 settings (`study.py`,
`sweep.py`), an exact-rational recomputation (`independent.py`), stored
results and eight tests. It replaces the relay's assigned delay (A04.3) by
a trace that harvesting leaves in a shared medium.

**Question, in current terms.** Leaves 3.2 and 1.3, and decision D004.
When consumers' activity leaves an environmental record that decays by
transport, does it make a longer internal record worth its cost, does that
recur, and does an internal record beat reading the environmental one?

**The model.** A carrier delivers to one of two sides each tick. Consumers
harvest there and each leaves one unit of residue on that side, whether or
not it forecast well. Residue sits in a well-mixed volume with through-flow,
so a fraction s survives each tick; the signed balance of the two outflows
obeys Z_t = s·Z_{t−1} + (1 − s)·Y_t. The next carrier chooses fairly with
probability 0.2; otherwise it gives weight 1 to repeating the last side
and weight N (total consumer density) to avoiding the side of one sampled
unit of outflow. A consumer of depth k keeps the last k sides and may take
j fresh samples of the outflow. Its income is A·R·W(k, j), with W the
mutual information between what it holds and the next side; it pays one
unit per stored side, 0.05 for common services and 0.05 per sample.

**What was set by hand.** The carrier and its response to marks, including
its sign ("this sign is a modelling choice"); that consumers of every depth
mark identically; the two-outlet geometry; every price ("accounting
examples ... not physical estimates"); the types and the order and timing
of their introduction; the fast-signal assumption. Heritable depth is
assumed. **Income is the information score**: "the forecast score still
sets income and the researcher supplies all designs"; "removing the score
changes survival".

**What was not set by hand.** The age structure of the record. A deposit's
share at age h is (1 − s)·s^(h−1), from loss proportional to
concentration. "No list of lags is an input." The rule "follows from loss,
without consulting the collector's memory."

**Findings.**

- A05.1 (recorded). A causal route through the medium. At A = 320 after
  depth 1, moving only the second-most-recent deposit from one side to the
  other changes the chance of the next delivery by 11.69 percentage points
  with the last visit unchanged.
- A05.2 (recorded). **One step, then none.** At A = 320 and s = 0.5 with
  one sample: a second stored side adds 0.008805 bits against a price of
  0.007521 and persists; a third adds 0.002455 against 0.007669 and does
  not. Edge rule: W(k+1) − W(k) > W(k)/(k + f).
- A05.3 (recorded; scan confirmed against `sweep.csv` here). **Recurrence
  is rare.** Over 100 retention fractions at each of four supplies:

  | Supply | Depth 2 grows | Depth 2 persists | 2 then 3 | 3's advantage created by 2 |
  | ---: | ---: | ---: | ---: | ---: |
  | 20, 80 (each) | 0 | 0 | 0 | 0 |
  | 320 | 27 | 21 | 0 | 0 |
  | 5,000 | 27 | 12 | 5 | 1 |

  The single case is s = 0.89 (0.883 to 0.892 at finer spacing). "The
  counts describe this mesh only."
- A05.4 (recorded). In that one case the second type was dispensable.
  Depth 3 grows at +0.0382 with feedback and −0.0129 with the signal held
  after depth 1, but "depth 3 grows at +0.2551 against depth 1 and reaches
  the same endpoint if it skips 2. The signal depends only on total
  density, regardless of who leaves the marks." Most of the change came
  from a lower price in bits as density rose, not from more information.
- A05.5 (recorded). **Common-task scoring: the task got harder for
  everyone.** A single stored side on the untouched signal holds 0.531004
  bits. Once consumers mark the medium, on the same footing:

  | Task | 1 side | 2 sides | 3 sides | Exact balance Z |
  | --- | ---: | ---: | ---: | ---: |
  | before consumers | 0.531004 | 0.531004 | 0.531004 | 0.531004 |
  | A = 320, after depth 1 | 0.008273 | 0.017078 | 0.019491 | 0.020323 |
  | A = 320, final | 0.007136 | 0.016105 | 0.018560 | 0.019406 |
  | A = 5,000, after depth 1 | 0.001644 | 0.003963 | 0.005777 | 0.012522 |
  | A = 5,000, final | 0.001015 | 0.003357 | 0.005188 | 0.011991 |

  At A = 320 lengthening the record on the first population's signal adds
  0.008805 bits and letting the signal change takes 0.000973 back.
  "Both communities adapt to a harder task ... Access to a new source of
  work remains unproved."
- A05.6 (recorded; arms read from `results.json` here). **Crossed
  interventions: opportunity against evidence.** At A = 320, s = 0.5,
  final communities:

  | Arm | What is changed | Sustained | Best bits | Gross |
  | --- | --- | --- | ---: | ---: |
  | live | nothing | 2 sides, 1 sample | 0.0161 | 3.05 |
  | reader's sample withheld, same charge | the reader loses its view of the record; the carrier still responds to it | 2 sides, 0 samples | 0.0161 | 3.04 |
  | independent returns | marks replaced each tick by those of an independent history with the same mass, ages, timing and bills | 1 side | 0.0286 | 8.05 |
  | signal held after depth 1 | the task is frozen | 2 sides | 0.0171 | 3.36 |
  | carrier follows marks | sign of the response reversed | 1 side | 0.3258 | 103.16 |
  | marks have no influence | carrier ignores marks | 1 side | 0.5310 | 168.82 |

  Growth of a second stored side when offered: +0.0854 live, +0.1820 with
  the reader's sample withheld, −0.5000 with independent returns, −0.4423
  when the carrier follows marks. So the reason to store a second side
  comes from the carrier's response to the record (the opportunity), not
  from the reader's access to the record (the evidence); the reader's own
  access lowers the value of storing more. With independent returns "the
  extra observation loses its value": older sides add exactly zero.
- A05.7 (recorded). **Memory against a trace: the cost of a reading
  decides.** Offer every depth zero to eight samples:

  | Supply | Cost per sample | Winner: stored sides | Samples | Bits |
  | ---: | ---: | ---: | ---: | ---: |
  | 320 | 0.05 | 1 | 8 | 0.011450 |
  | 320 | 0.50 | 2 | 0 | 0.015790 |
  | 5,000 | 0.05 | 1 | 8 | 0.002656 |
  | 5,000 | 0.50 | 3 | 0 | 0.005076 |

  "The shorter buffer can win while knowing less." On the final A = 320
  task one side with eight samples holds 0.012822 bits against 0.016105 for
  two sides with one sample, saves 0.65 units and grows at +0.2218 against
  the settled two-side population; it invades the three-side population at
  A = 5,000 at +0.3401. Eight "was the largest offered count ... with no
  estimate of the optimal sensor".
- A05.8 (recorded, derived). The record is a sufficient statistic. "With
  exact Z and the last side, older observations add zero for every
  retention rate."
- A05.9 (recorded, derived). A cheaper reader still. One binary comparison
  of the two flows, with the latest contribution subtracted, identifies the
  previous visit when s ≤ 1/2 and holds 0.015988 bits with one stored side
  at A = 320. It could invade both final populations even if the
  comparison cost as much as a stored side (bills below 1.034 and 1.052
  would still pay). Only the sampled readers were followed through
  establishment.
- A05.10 (recorded). At A = 5,000 and a sample cost of 0.50, a third stored
  side still gains a new advantage from feedback (+0.0615 live, −0.0073
  held) though the winners take no samples: "their activity still leaves
  marks that guide carriers."
- A05.11 (my reading of `results.json`; not in the report). The relay's
  stop at depth 3 is not general. The arm `relay_charge` (the old assigned
  delay with the same flat 0.10 charge) at A = 5,000 sustains depths 1 to
  4, the fourth entering at +5.1158, with a best score of 0.2965 bits. The
  kit's README gives the reason in general terms: "a common per-head charge
  can favour a larger buffer by making the first slot relatively
  expensive."

**How checked, and verdict.** Two routes to every pivotal forecast inside
the kit (moment propagation, and exact rational arithmetic working
backwards), two integrators, checks of mass and power budgets. The README
is exact about the limit: "both are calculations of the same proposed
process. This is a numerical and algebraic audit, not empirical
replication." The report's verdict: "yes, under narrow conditions ...
With cheap extra samples, a one-slot reader won"; "keep the recurrence
claim conditional on the cost of reading the trace. The mechanism can
change which memory pays. It has yet to explain why a longer internal
record would beat the available ways of reading the surroundings."
Written "for joint review"; **no joint review verdict is recorded.** A06
restates its numbers. Derived and simulated; internally audited; not
reviewed.

**Self-checks run here.** `test_trace.py`: pass, 8 tests in 2.4 s.
`test_trace.py --full --workers 4`: pass in 35 s ("all archived outputs
independently replayed in memory"). `independent.py`: ran. The kit's own
module is named `trace.py`, which collides with a standard-library module,
so these were run with the kit's folder first on the import path, after
reading `trace.py`.

**What it does not show** (recorded). "It supplies neither a physical
engine nor a way to finance the new designs." The cost of a timely reading
at a given precision "relative to carrying one more observation" is the
"most consequential missing quantity". The scan "counts outcomes on a
chosen mesh. It does not estimate their frequency in nature." The cited
studies of footprints and trails "motivate ingredients. None supplies the
parameter choices or predicts these results."

**Standard and scope.** Existence, heredity assumed. The opportunities are
less prescribed than in any other ladder model here, since the age
structure of the record follows from transport; the carrier's response and
all designs are still supplied, and rule 7 is not met.

**Overlap.** Decision D004 and proposals N001 to N003 (see
`PROPOSED-LEDGER.md`). I001 measured that the depletion left in a
self-organised medium carries information about past occupancy and about
the substrate to come; A05 is a hand-built model in which such a record is
read and competes with internal memory. The two share no code or
construction.

---

## A06. Literature: who needs to remember?

`03_Assignments/06_Literature/`

**What it is.** A ten-page literature review (markdown and PDF), a
bibliography of 18 new entries, and on its last two pages a proposed
comparison that was not run. The archive README: "there is no completed
assignment 07 in this snapshot."

**Standing.** A literature review. Under `QUARANTINE.md` it feeds
`literature/` under that folder's rules and does not enter the result
ledgers. None of its sources was opened for this inventory, so every line
below is what the review says a source reports.

**What it covers** (as reported by the review).

- Traces that change later behaviour without an intended recipient: ant
  nest building (Khuong et al. 2016), bumblebee footprints (Wilms and Eltz
  2008; Eltz 2006), ants' exploration with traces left in place (Hunt,
  Franks and Baddeley 2020).
- When a trail helps: slime moulds avoiding their own slime (Reid et al.
  2012; Smith-Ferguson et al. 2017, where the advantage depends on the
  maze); ants with both route experience and trail pheromone (Czaczkes et
  al. 2011).
- Carrying less: delayed access raising memory use (Fu and Gray 2000);
  over-use of reminders (Gilbert et al. 2020); evolved controllers that
  leave and detect markers (Mahato et al. 2024); a learner's own fading
  path letting a smaller controller match a reward comparison (Martin et
  al. 2026, a preprint).
- A definition of substitutes and complements for information (Chen and
  Waggoner 2016), and a chain rule for counting joint evidence once.
- Recurrence: niche construction with lagged responses (Laland,
  Odling-Smee and Feldman 1999); agents that change how fast their
  environment switches, where rivals can invade when the benefit is shared
  (Lee, Flack and Krakauer 2024); the value of information depending on
  whether noise is shared (Rivoire and Leibler 2011).
- Who makes the forecast: collective gradient tracking (Berdahl et al.
  2013); predictive information in retinal populations (Palmer et al.
  2015); interventions on correlations (Kolchinsky and Wolpert 2018).
- How many readings count: the number of samples against the number of
  effectively independent measurements in cellular sensing (Govern and ten
  Wolde 2014); longer integration yielding more prediction at lower return
  per bit (Tjalma et al. 2023); the scope of Still et al. (2012), whose
  drive "receives no feedback from the system".

**The review's own conclusions** (recorded). "One action can change both
what it pays to predict and where the evidence for that prediction
persists. The two effects can favour opposite changes in memory." "The
proceeds, the evidence and the opportunity may reach different parties."
"A larger store, a longer integration time and more access to work can
each occur without the other two." "The papers reviewed address parts of
this comparison. The joint claim remains a hypothesis."

**The proposed comparison, not run** (pages 9 and 10). Hold the final
one-sample population of A05 fixed (A = 320, s = 0.5, N = 1.45413283,
R = 0.40747591). Offer depths 1 and 2 the same zero to eight inspections
in two forms: independent draws, or repeated looks at one site that
refreshes at a finite rate (benchmark: refresh rate times the interval
equal to ln 2). The outcome is the sign of the difference between the best
one-side reader's growth and the best two-side reader's. Its baseline, from
A05's stored results: two sides and one read 0.016105 bits, growth 0; one
side and one read 0.007136, −0.1695; one side and eight reads 0.012822,
+0.2218; two sides and no read 0.015988, +0.0174. "Even the two-slot
design gains by declining a reading."

**Overlap.** This proposal is proposal N003 in `log/proposals.md`, and its
sources are the leads listed in N004.

---

# Exploratory groups

`05_Exploratory/`. The archive README: "treat them as exploratory ... they
have no formal verdict." None has a writeup. Where a script was run here
its output is reported as **my run of an unreviewed script**, which is
weaker than anything above.

## E1. Coevolution variants

`05_Exploratory/Coevolution/`: `coevolve.c` (identical to M4), three
variants made by text substitution (`leak.c`: every shallower parasite
earns a fixed fraction; `next.c`: 8% one step short; `noimm.c`: no
immigration), two driver scripts, 57 raw run outputs and
`partial_results.csv`. These are the raw runs behind M4.3 and M4.6. The raw
8% leak runs end with mean host depth about 7.3 at the largest supply, as
M4.3 reports. No separate finding. Not rerun (needs gcc and long runs).

## E2. Frontier pilots

`05_Exploratory/Frontier/`: `pilot.py`, a deterministic
differential-equation version of M5 (variation by a small mutation term,
with an optional paid joint upgrade that is off by default) and switches
for blind receivers, static words, hidden words and a leak floor; 30
time-series CSVs from earlier variants of the
stochastic model (paired, split, founders, blind, exposed, no observer,
supply only, fixed observers, several purchase and loss rates); and
`repeating/` with two summarised runs. No stored output for `pilot.py`, no
verdict. The final rows of the CSVs agree in kind with M5.4 (my reading):
no observers, depth 0 and power about 77; observers frozen, depth 5 and
power about 75; larger supply, depth 12 with mean near 1.3. `pilot.py` is a
second, differently built implementation of the M5 rates and could be used
to cross-check them. Not run.

## E3. Limits

`05_Exploratory/Limits/eco.py`: a sweep of the M7a community over base
cost, total supply and supply profile (the function also accepts the
doubling law; the sweep uses constant velocity). No stored output. My run
(0.7 s): for the steepest profile
(α = 2) at base cost 1.5 the greatest surviving record is 2 bits at every
supply from 20 to 100,000, and at base cost 3 it is 2 bits at supply 20 and
3 bits from 100 upward. So with a steep profile more supply does not raise
the record. Unreviewed.

## E4. Priced ladder drafts

`05_Exploratory/Priced_ladder/`: early versions of the relay
(`relay1.py`, `relay3.py` with a cost of three per depth, a two-type
version in `testrelay.py`, `testdynamics.py`). No stored output. My run of
`relay3.py`: stops at depth 3 at A = 320, 1,280 and 5,000; at A of 50,000
and above the solver does not converge at the second step, so nothing can
be concluded there. Superseded by M3 and A04.

## E5. Relay variants

`05_Exploratory/Relay_variants/`: `test.py` (the probe that
`legacy/README.md` cites, in an earlier form), `lower.py`, `dyn_tmp.py`,
the original relay code and copies of M3's outputs (byte-identical to
`02_Models/03_Priced_ladder/results/`). `dyn_tmp.py` changes which stored
symbol a consumer relays ("oldest", "uniform" over its record, "youngest")
and the copy strength. The archive README singles these out: "the early
relay variants are separate from the independently reviewed audit in
assignment 04. They have no formal verdict."

My run of `dyn_tmp.py` (1.5 s): with the original rule (oldest, copy
strength 0.8, A = 320) the sequence stops at depth 3, as M3 and A04
report. With the uniform rule it does not coexist but replaces: at
A = 5,000 and copy strength 0.25 each deeper type displaces the previous
one and the sequence reaches depth 4 before stopping at 5; at copy
strength 0.5 it reaches depth 3 with depth 4 marginal (+0.0015). Scores
are small (0.01 to 0.08 bits). Together with A05.11 this says the relay's
stop at depth 3 belongs to one rule and one set of prices. Unreviewed.

## E6. Self-financing draft check

`05_Exploratory/Self_financing/check.py`: an earlier form of M1's script.
My run reproduces M1.1 and M1.4.

---

# The archive's research log

`01_Programme/Log_and_method/predictive_reach_research_log.md` was read for
review verdicts only. It records joint reviews for assignments 01 and 02
and stops there; the README confirms that "later work is filed separately".
Its verdicts are quoted under A01 and A02. Its standard for a claim of
necessity is worth recording as a method note, since reviews applied it:
"one feasible rival that reaches the target can defeat the claim.
Necessity requires an informed strategy that succeeds and a bound that
rules out every simpler rival under the same constraints." The log's
process and its section references belong to the earlier workstream and
are not used. `research_assignment_guide.md` is a process document and was
not inventoried.

---

# Summary against the four parts of the root question

Each cell says what the item contributes to that part, at what strength.
"None" means it does not address the part. No item meets the
self-organisation standard.

| Item | Acquisition | Function | Self-reinforcement | Generalisation |
| --- | --- | --- | --- | --- |
| M1 self-financing review | None (predictive slot designed in; M1.4 quantifies seeding from the output reservoir) | Existence in a designed device, narrowed: holds at mean power, first cycle after a switch unaccounted | Bounded. The reinvestment optimum needs supply that grows with predictive slots (M1.2) | None |
| M2 nested ladder | None | None (no prediction in the model) | Shows only passage through a prescribed sequence; depletion can reverse selection (M2.5) | None |
| M3 priced ladder, relay | None | Assumed (income equals the score) | Relay: two further openings by an assigned rule, then stop | None |
| M4 coevolution | None | Assumed by depth | Loss avoidance over a fixed supply; capacity rises as external harvest falls | None |
| M5 predictive frontier | None (seed supplied) | Assumed (success rule written into rates); removing the receiver's information gives depth 0 | Climb to a derived ceiling under an arms race; reinvestment not needed when variation is supplied (M5.7); simpler ecology earns more | Greatest capacity and mean move apart (M5.10) |
| M6 thesis note | None | Bounds only (M6.1, M6.2) | Concavity on a fixed task (M6.4) | None |
| M7a reach ladder | None | Assumed (a catch gates fuel) | None at fixed supply: a fixed finite set of tasks | Derived: extent per bit from a shared law, 63 against 3 times for six bits; the advantage needs the question to arrive after the record (M7.9); invasion and reach are different tests (M7.1) |
| M7b thermal switch | Derived, physics alone: a coupled thermal switch holds predictive information before any use | Illustration with an assumed port | None | None |
| M7c spring chain | None | Existence in a designed cycle: threshold q_1 > T_cold/T_hot | None | Which modes pay is set by delay (M7.14) |
| A01a engine | None | Existence, derived and reviewed: zero work without information, a closed-form curve with it | None | None |
| A01b E. coli (literature) | A population writes the cue it reads | Review: necessity for power or total work open | "Persistence without expansion" | None |
| A02 optics | None | Designed | One step in which use raises the marginal value of information, by loss avoidance, reversible with geometry | None |
| A03 financing | None | Existence, with the score outside the dynamics; disconnection control (A03.5) | Financing helps establishment once; fungible; affordability erodes retention; surplus peaks while information rises | None |
| A04 ladder audit | None | Shows the score is the income | Relay's rise is relative to a task its own residents degraded; a frozen simpler community predicts more | States that a next-symbol score cannot measure reach |
| A05 traces | A record written by use, with derived age structure | Assumed (income equals the score) | Recurrence in 1 of 400 settings, and there dispensable | Memory against re-reading decided by the cost of a reading |
| A06 literature | Sources on traces | Sources | Sources; the joint claim "remains a hypothesis" | None |

# Which models prescribe their opportunities

Recorded where the archive says so, otherwise my reading.

**Prescribed outright.**

- M2 nested ladder: sources nested by construction.
- M3 fixed-signal priced ladder: lag structure chosen by hand.
- M4 coevolution: benefits assigned by depth.
- M1, A01a, A02, A03, M7c: a single designed task or device. There is no
  sequence at all.

**Generated by the residents, through a rule set by hand.**

- M3 relay: each depth writes the lag one beyond itself (A04.3).
- M5 predictive frontier: the reason for the next bit (observers catching
  up) arises from the dynamics; the rungs themselves are identical gates
  supplied without limit (M5, item 3).

**Partly derived.**

- M7a reach ladder: how much extent each further bit unlocks is derived
  from the law of motion; the reward at every horizon is prescribed, and
  the set of horizons is fixed and finite.
- A05 traces: the age structure of the record is derived from transport;
  the carrier's response to it, and all designs, are prescribed. The
  result is largely negative.

**None** of the archive's models generates a sequence of opportunities from
supply, transport and depletion alone, and none does so without assuming
agents with heritable capacity. The current programme's statement that the
legacy models show passage through a given sequence, not its origin, holds
for the archive too, with the two partial exceptions just named.

# Self-checks run for this inventory

All in scratch copies outside the repository, with `python3 -I`, no
network, each under two minutes.

| Item | Script | Result |
| --- | --- | --- |
| M1 | `reinvestment_checks.py` | pass |
| M2 | `ladder_checks.py` | pass |
| M3 | `priced_ladder.py`, `priced_relay.py` | pass, pass |
| M4 | `coevolution_checks.py` (exact part) | pass |
| M4 | `coevolution_checks.py --simulate` | not run (102 long runs) |
| M5 | `analysis.py`, `coexistence.py`, `retention.py` | pass, pass, pass |
| M5 | `check_traces.py` on archived runs | not run (run data absent) |
| M5 | `experiments.py --quick`, 12 cases, one seed; `check_traces.py` on them | ran, consistent with the summary table; pass |
| M5 | full 356 runs; `original/coord_sweep.py` | not run (too long) |
| M6 | `harvest_checks.py` | pass |
| M7 | `prediction_limits.py` | pass |
| A01 | `assignment_01a_check.py` | pass |
| A02 | `assignment_02a_check.py`, `assignment_02b_check.py`, `independent_audit.py` | pass, pass, ran |
| A03 | `receiver.py`, `validate.py`, `coordinator_check.py` | pass, ran, pass |
| A04 | `test_audit.py` | pass (7 tests) |
| A05 | `test_trace.py`, `test_trace.py --full`, `independent.py` | pass (8 tests), pass, ran |
| E3, E4, E5, E6 | `eco.py`, `relay3.py`, `test.py`, `lower.py`, `dyn_tmp.py`, `check.py` | ran; unreviewed scripts with no stored output to compare |
| E1, E2 | C variants, `pilot.py` | not run |

No check failed. Figure scripts (`figures.py`, `plots.py`) were not run.
Scripts that import a neighbouring file were run through a small launcher
that adds the script's own folder to the import path.

# What was not read

- By instruction: `01_Programme/the_evolution_of_predictive_reach.*`,
  `01_Programme/predictive_reach_charter.*`, and everything under
  `04_Earlier_editions/`.
- Not in the repository: the 362 run CSVs of M5 (`runs/`, `parts_runs/`,
  `controls/`). Only `all_cases.csv` was available for those conditions.
- Not opened: the reference collection under `01_Programme/References/`;
  the A06 bibliography file; figure PDFs (`02_Models/05_Predictive_frontier/figures/`,
  `02_Models/07_Prediction_limits/source/*.pdf`, `02_Models/06_Thesis/lab/tex/*.pdf`);
  the `.tex` sources, whose PDFs were read; `START_HERE.html`; the PDF of
  the research log (the markdown was read).
- Read in part: `assignment_02_review.pdf` and `assignment_03_review.pdf`
  (the coordinator's own pages were read; the pages that reprint the memos
  were read in the memos' original files); `assignment_02b.md` (all but its
  closing section); `predictive_reach_companion.md` and
  `research_assignment_guide.md` (headings only; process documents).
- No source cited by any archive document was opened. Every statement
  about a published paper above is the archive's.
