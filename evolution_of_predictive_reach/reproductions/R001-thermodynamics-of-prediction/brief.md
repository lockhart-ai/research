---
id: R001
date: 2026-12-19
papers: [still2012-prediction, quenneville2018-nostalgia-dissipation]
bears_on: why prediction is efficient; the cost of a record (leaf 1.3; K04, K05)
language: Python (exact calculation; no simulation core needed)
status: proposed
---

# R001: wasted work equals memory that does not predict

## The fundamental question (verbatim)

> Under what conditions does the dissipation of free energy give rise to the progressive accumulation of predictive information within localized physical structures?

This reproduction serves the owner's second point: that prediction can
make a driven system dissipate less of the work done on it, which is a
reason for predictive records to be favoured. It rebuilds the result that
point rests on.

## Papers and how they were read

- [Still et al. 2012](https://doi.org/10.1103/PhysRevLett.109.120604),
  "Thermodynamics of prediction". Read in full as the arXiv version,
  including the footnote that holds the derivation
  (`literature/notes/still2012-prediction.md`).
- [Quenneville and Sivak 2018](https://doi.org/10.3390/e20090707) (not read
  in full), "Energy dissipation and information flow in coupled Markovian
  systems". Sections 1 to 3 and the start of the discussion were read
  (`literature/notes/quenneville2018-nostalgia-dissipation.md`). The
  builder reads the rest before writing code.

## What the papers state

Still et al. 2012. A system with state s is driven by a signal x that it
does not affect, in contact with one heat bath, in alternating steps: the
signal changes at fixed system state (work is done), then the system
relaxes at fixed signal (heat is exchanged). Memory is the mutual
information between the system's state and the present signal; predictive
information is the mutual information between that state and the next
signal.

| Target | Statement | Where |
| --- | --- | --- |
| T1 | In one work step, the average dissipated work in units of kT equals memory minus predictive information. An equality. | Their equation 14 |
| T2 | Over a whole protocol, average dissipated work equals the sum over steps of (memory minus predictive information), minus the change in nonequilibrium free energy during relaxation. An equality. | Their equation 17 |
| T3 | Hence the sum of (memory minus predictive information) is a lower bound on total dissipated work, which is itself at most the excess work when the system starts in equilibrium. | Their equation 18 |

Quenneville and Sivak 2018 put numbers on this for two-state systems
driven by a two-state Markov signal at steady state.

| Target | Statement |
| --- | --- |
| T4 | The share of total dissipation that occurs in work steps (the ratio of T1's quantity to total dissipation) tends to 1 / (1 + k_env / k_sys) for weak driving in the continuous-time limit, where k_sys is the system's equilibration rate and k_env the signal's switching rate. |
| T5 | Across the parameter ranges they explore, that share lies between 1 / (1 + k_env / k_sys) and 1, reaching 1 when the system equilibrates much faster than the signal changes. |

## What counts as a match

- T1 to T3: exact. Both sides are computed from the joint distribution of
  system and signal for a finite protocol. They must agree to rounding
  (relative difference below 1e-9) for every system kernel and signal
  tested, including signals that are not stationary and not Markov, since
  the paper claims the result for any signal.
- T4: the computed share approaches the formula as driving strength and
  time step are reduced, with the difference shrinking at each halving.
- T5: no point in a stated grid of parameters falls outside the range. A
  violation would be reported as a finding, since the paper proposes the
  range from numerical evidence and does not prove it.

## The step beyond (one, registered here)

Hold the size of the system's memory fixed and vary how it responds to the
signal. For the two-state system and each of the programme's four fuel
sources used as the signal (`iterations/I010-rising-curve/design/`), find
the response that dissipates least and the response that holds the most
predictive information, and report whether they are the same.

This is the paper's own closing conjecture, that a system keeping memory
must be predictive to approach the least dissipation, tested on sources
with nothing to know, something to know in the last form, and more to know
beyond it. It tells us whether lower dissipation points toward prediction
in the simplest case, and by how much: a number in kT per bit that later
models can use as a physically derived cost of a record that does not
predict, in place of a cost set by hand.

## What it does not show

The signal is not affected by the system, so nothing here bears on the
reciprocal relationship. There is no load: work not dissipated is not
captured or used. Nothing persists or is copied, so nothing accumulates.
The system's response is chosen by us; no dynamics selects it.

## Ledger entries this would mark as reproduced

K04 (Still's relation) and K05 (one more predictive nat at fixed memory
saves one kT per update).
