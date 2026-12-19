---
id: R001
date: 2026-12-19
papers: [still2012-prediction, quenneville2018-nostalgia-dissipation]
bears_on: why prediction is efficient: a loss that prediction avoids (leaf 1.3; K04, K05)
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

Versions: Still et al. as arXiv:1203.3271v3; Quenneville and Sivak as the
journal text, with arXiv:1807.00116v1 beside it.

- **T1 and T2 are identities.** Both sides are computed from the joint
  distribution of system and signal for a finite protocol and must agree
  to an absolute tolerance of 1e-9 kT, for every system kernel and signal
  tested, including signals that are not stationary and not Markov.
- **T3 is two inequalities, and each is tested as one.** The slack of each
  must be at least −1e-9 kT. The lower one needs relaxation steps that
  preserve the Gibbs distribution for the current signal. The upper one
  needs the system to start in equilibrium with the first signal. A test
  that demanded equality would reject a correct implementation.
- **A case where the bound is strict**, supplied by the independent review
  and checked by us: a two-state system with an energy gap of kT ln 3
  favouring the state that matches the signal, started in equilibrium; the
  signal is redrawn fair and independent, and the system relaxes fully.
  Memory minus predictive information is 0.130812 nats and total
  dissipation is (ln 3)/4 = 0.274653 kT. The implementation must report
  this gap, not close it.
- **T4 and T5.** The paper gives an expression at finite time step (their
  equations 9 and 10) and its continuous-time limit. Each grid point is
  compared first with the finite-step expression. Convergence to the limit
  is shown separately, by halving the time step. A point is called a
  violation of T5 only against the expression that applies to it.

## The step beyond (one, registered here)

Does lower total dissipation point toward prediction?

- *What is held fixed.* The system has two states. The family searched is
  declared before any result is seen: a grid of energy gaps between the
  two states for each signal value, a grid of relaxation rates, and one
  cycle duration.
- *What is compared.* Total dissipation over a cycle, including the
  relaxation step. At fixed memory the work-step part is settled already:
  by T1, the response that wastes least in the work step is the one that
  predicts most, so comparing those two would test nothing.
- *What is reported*, for each of the programme's four fuel sources used
  as the signal: the range of predictive information over the family; the
  global minimum of total dissipation; and the excess total dissipation of
  the least dissipative response among those that predict most, over that
  minimum.
- *The outcome that changes the next decision.* An excess beyond
  tolerance on a source with something to know means the least wasteful
  response and the most predictive one are different responses: lower
  dissipation does not by itself favour prediction, and the case for
  prediction has to rest on return (R002, R003). No excess means that in
  this family it does. A flat range of predictive information, as on
  `no_structure`, is uninformative and is reported as such.

This does not price a record. The saving in the work step is not the cost
of maintaining a memory, and no cost per bit for later models is drawn
from it.

## What it does not show

The signal is not affected by the system, so nothing here bears on the
reciprocal relationship. There is no load: work not dissipated is not
captured or used. Nothing persists or is copied, so nothing accumulates.
The system's response is chosen by us; no dynamics selects it.

## Ledger entries this would mark as reproduced

K04 (Still's relation) and K05 (one more predictive nat at fixed memory
saves one kT per update).
