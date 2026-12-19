---
id: R002
date: 2026-12-19
papers: [boyd2017-requisite-variety, boyd2017-correlation-powered (no note yet)]
bears_on: free energy out of reach without information: the first half of the central hypothesis (leaves 1.1, 1.2)
language: Python (exact calculation on small Markov chains; no simulation core needed)
status: proposed
---

# R002: an engine that needs memory to extract work

## The fundamental question (verbatim)

> Under what conditions does the dissipation of free energy give rise to the progressive accumulation of predictive information within localized physical structures?

From the central hypothesis in the same file:

> Where additional predictive information enables access to previously inaccessible free energy, and the resulting return exceeds the physical costs of acquiring, maintaining and exercising that capability, conditions exist for its persistence and further development.

This reproduction serves the first clause. It rebuilds a published system
in which a structured input is a source of work that an engine without
memory cannot touch and an engine with memory can, with every joule
accounted for. In I010 that premise was a rule we wrote. Here it follows
from detailed balance.

## Papers and how they were read

- [Boyd et al. 2017a](https://doi.org/10.1007/s10955-017-1776-0) (not read
  in full), "Leveraging environmental correlations: the thermodynamics of
  requisite variety". Read from the PDF the owner supplied: the abstract,
  introduction and summary of results in full; Section III (the bounds and
  the exact work expression) and Section IV A (memoryless engines, their
  equation 14 and figures 4 to 6) in full on 19 December; the rest in part
  (`literature/notes/boyd2017-requisite-variety.md`).
- [Boyd et al. 2017b](https://doi.org/10.1103/PhysRevE.95.012152) (not read
  in full), "Correlation-powered information engines and the
  thermodynamics of self-correction". Read as arXiv:1606.08506 on 19
  December: the engine's design (their Section IV B and figure 4) and the
  results with and without input errors (their equations 9 and 12, figures
  10 and 11). Appendix B, which holds the full transition matrix, has not
  been read. The builder reads both papers in full before writing code and
  writes the missing literature note.

## What the papers state

The setting. An engine with a finite number of internal states meets one
input symbol at a time. Engine and symbol together make thermally
activated transitions that obey detailed balance; the energy change of each
transition is kT times the log ratio of reverse to forward transition
probabilities. Work per symbol follows from the joint distribution of
engine state and incoming symbol and from the transition matrix (2017a
equation 13; 2017b equation 1).

| Target | Statement | Where |
| --- | --- | --- |
| T1 | An engine with one internal state acting on binary input with a fraction b of zeros produces average work kT (b − b′) ln(p/q) per symbol, where p and q are its two transition probabilities and b′ = (1 − q) b + (1 − b) p is the fraction of zeros in the output. Its work depends on the input only through b. | 2017a equation 14 and the text before it |
| T2 | Maximised over p and q, that work is zero at b = 1/2 and never exceeds kT/e for any b. The best p and q are given in closed form with the Lambert function and each has a least value of 1/e. | 2017a figures 5 and 6 |
| T3 | The period-2 input (0101… or 1010… with equal probability) has b = 1/2 and is perfectly predictable from one symbol. By T1 and T2 no engine with one internal state extracts work from it. | 2017a Section III; 2017b Section IV A |
| T4 | A three-state engine (states A, B, C; control parameters δ and γ; transition diagram in 2017b figure 4) driven by the period-2 input produces, once synchronised, average work kT (1 − δ)/e per symbol. | 2017b equation 9 |
| T5 | When the input slips phase with probability c per symbol, and γ = 1, the same engine produces average work kT (1 − δ)[δ + c − c(2δ + e)] / (2ec + δe(1 − c)) per symbol, which lies between −kT (e − 1)/(2e) and kT/e. | 2017b equation 12 |
| T6 | The largest work over δ falls as c rises and vanishes at c = 1/(1 + e), about 0.269. Above that the engine cannot produce net work however it is tuned. | 2017b figure 11 |

## What counts as a match

- T1, T4, T5: the work computed from the transition matrix and the joint
  distribution agrees with the closed form to rounding (relative
  difference below 1e-9) on a grid of parameters. T5 at c = 0 must reduce
  to T4.
- T2: the numerical maximum over p and q agrees with the closed form for
  the best parameters and never exceeds kT/e; it is zero at b = 1/2.
- T3: for the period-2 input, the work of a one-state engine is at most
  zero for every p and q.
- T6: the value of c at which the best work reaches zero is 1/(1 + e)
  within 1e-6.
- **Energy, tested by itself.** Over a cycle the change in internal energy
  equals heat in minus work out, exactly. The brief's SPEC states which
  costs of advancing the tape are outside the accounting.
- **Entropy, tested separately.** Work is at most kT ln 2 times the rise
  in entropy rate from input to output. For the synchronised case the
  paper's Appendix B gives the output's entropy rate. With phase slips the
  output can hide the engine's next state, so the entropy of one output
  symbol given the hidden state is not the output's entropy rate. The rate
  is bracketed from output histories with and without the initial joint
  state of source and engine known. If the bracket straddles the value the
  inequality needs, at the history length used, the check is reported as
  unresolved and not as passed.

Versions: 2017a from the owner's PDF (arXiv:1609.05353, 11 March 2017);
2017b as the latest arXiv version of 1606.08506, recorded by the builder,
with the journal text beside it.

## The step beyond (one, registered here)

Is the predictive information an engine holds a ceiling on the work it
can extract?

- *The quantity.* The mutual information between the engine's internal
  state and the next input symbol, immediately before they meet.
- *Why not "work per bit".* Three control points, from the independent
  review, with γ = 1. The work values follow from the paper's equation 12
  and we have checked them; the information values are the reviewer's
  calculation and are reproduced by the builder.

  | Phase-slip rate c | δ | Information held | Work, kT per symbol |
  | --- | --- | --- | --- |
  | 0 | 0.25 | 1 bit | 0.27591 |
  | 0 | 0.75 | 1 bit | 0.09197 |
  | 0.5 | 0.5 | 0 | −0.12642 |

  The same information goes with different work, and zero information
  goes with a loss. Work is not a function of information held.
- *What is tested.* For unbiased input and a stationary engine, work out
  is at most kT ln 2 times that information, in bits, under the same
  accounting. The reviewer derives this from the local work bound of
  [Boyd et al. 2018](https://doi.org/10.1103/PhysRevX.8.031036) (not read
  in full), their equation 14; the builder reads it and confirms the
  conditions before the test is run.
- *What is plotted.* At each fixed phase-slip rate, the best attainable
  work over δ and γ under each budget of information held, with idling
  (no work, no information) always allowed.
- *The outcome that changes the next decision.* If the ceiling holds and
  the best attainable work rises from zero as the budget rises, the first
  clause of the central hypothesis has a quantitative form in a system
  with full accounting: information held bounds work extracted, and more
  of it opens more. If the ceiling fails, the accounting differs from the
  paper's somewhere; that is a mismatch, and it stops the step.

## What it does not show

The engine is designed, not arrived at. Its memory costs nothing: there is
no charge for having three states, so the second clause of the hypothesis
(return against cost) is not posed. The input is not affected by the
engine beyond the symbols it has already passed. Nothing is copied and
nothing accumulates.

## Ledger entries this would mark as reproduced or correct

Every ledger entry that cites 2017a rests on a partial reading; they are
listed and re-checked in the results pull request. So is the pointer about
ratchets that the coordinating session got partly wrong from memory on 18
December.
