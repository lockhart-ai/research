---
key: stopnitzky2019-free-running
citation: Stopnitzky E., Still S., Ouldridge T. E., Altenberg L. "Physical limitations of work extraction from temporal correlations." Physical Review E 99, 042115 (2019).
link: https://doi.org/10.1103/PhysRevE.99.042115
type: peer-reviewed
read: full main text of the arXiv version, arXiv:1808.06908v1 (19 August 2018). The appendix was not read. Only v1 was read, so changes made for the journal version are not known to us.
checked: 2026-12-17
bears_on: [Q1.2, Q1.4, K11, K13, alert C2]
---

## What it asks

Engines have been proposed that extract work from one heat bath by using
temporal correlations on an input tape. What happens to them when their
dynamics are required to be physically realisable without an external
driving protocol?

## What it shows and how

What the paper states.

**Setting.** A device with two internal states couples to one tape bit at
a time (the model of Boyd, Mandal and Crutchfield 2017). Interaction
steps exchange heat with a bath; switching steps, in which the next bit
arrives at fixed device state, exchange work. The input is an alternating
string of 0s and 1s, so single symbols carry no bias and any gain comes
from the temporal correlation. "Free-running" means that during an
interaction the joint device-bit state relaxes under time-continuous,
time-homogeneous dynamics obeying detailed balance. Formally the
transition matrix must be the exponential of a reversible rate matrix.

**Results.**

- Such matrices have only positive eigenvalues. Following a period-2
  input needs negative eigenvalues, and a longer period would need complex
  ones, which no reversible matrix has. The device also stays put in at
  least a quarter of the interaction steps.
- Best free-running design found by an evolutionary search: about
  0.0146 kT per input symbol, under 4% of the roughly 0.368 kT of the
  earlier design that ignored the constraint. In a random sample, 0.3% of
  free-running matrices gave positive work against 11% without the
  constraint. These are numerical findings for this model, not bounds.
- A bound (Eq. 8): work per symbol is at most kT times (predictive
  information about the next input, minus memory about the outgoing bit,
  plus the change in single-symbol entropy of the tape).
- With an external, time-dependent protocol applied during the
  interaction, a device is constructed that extracts kT ln 2 per symbol,
  all that the input offers, in the quasi-static limit.

The discussion says that for efficient work-extracting systems to emerge,
for instance through evolution, they would have to become actively
driven, and points to the need for a higher-level control structure.

## What it leaves open

Named by the paper: inputs with other correlation structure; the trade-off
between power and efficiency when the protocol must run in finite time;
whether hierarchical control can emerge in an evolutionary search.

## What it means for us

Our reading:

- **How it bears on Still's other results.** The 2012 equality is
  untouched: it concerns the loss in a driven system and needs no
  protocol. What this paper limits is the other side, the conversion of
  predictive information into work. The bounds of Still 2020 (work at most
  kT' per relevant nat) are reached only with applied protocols, and a
  device left to relax cannot get near them in this example.
- **Eq. 8 has the 2012 structure.** Predictive information enters with a
  plus sign and memory with a minus sign, in a setting with a work output.
- **Scope of "free-running".** The limit is for relaxation toward
  equilibrium with one bath. A subsystem held out of equilibrium by a
  second source (a chemical potential difference, say) need not obey
  detailed balance and could have the oscillatory dynamics that tracking
  needs. It would pay for that drive. The paper's own suggestion of a
  control hierarchy is the same point.
- **For K11 and K13.** The manuscript's realisation is externally
  clocked, and K13 lists the autonomous clock as not shown. This paper
  gives a concrete reason why the clock is not a detail: without it the
  work step cannot be followed by an efficient recovery.
- **For alert C2.** L001 recorded this from the abstract. The full text
  supports the alert and narrows it: the numbers are for a two-state
  device and a period-2 input.
