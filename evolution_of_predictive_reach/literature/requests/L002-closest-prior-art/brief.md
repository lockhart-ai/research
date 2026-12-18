---
id: L002
date: 2026-12-17
type: specific question
status: planned
---

# Literature request L002: full reads of the closest prior art

## Purpose

L001 found works that come close to what the programme plans next. Before the
function iteration is designed, we need to know exactly what each one shows,
how, and what it leaves undone. Abstract-level knowledge is not enough here.

## Read in full

1. Rivoire and Bunin, arXiv:2512.01007, and its companion Bunin and Rivoire
   2025, PNAS, doi:10.1073/pnas.2425753122. L001 recorded the preprint's title
   as "Learning to outgrow the competition: reaction-diffusion systems that
   adapt to time-dependent environments"; a later check of the arXiv page
   returned "Adaptation to time-varying environments in a reaction-diffusion
   model". Establish the current title, the version history and whether the
   geometry is a chain or a ring, and correct `notes/rivoire2025-rd-adaptation.md`.
2. Bartlett and Louapre 2022, Phys. Rev. E 106, 034401 (arXiv:2210.05227),
   including its supplement if one exists.
3. Corominas-Murtra, Seoane and Sole 2018, doi:10.1098/rsif.2018.0395.
4. Lindgren, Eriksson and Eriksson 2004, on information in reaction-diffusion
   patterns (in `leads.md`).
5. Mahara et al. 2004 and any other thermodynamically consistent or reversible
   Gray-Scott model (in `leads.md`; see also `notes/mahara2010-entropy-balance.md`
   and `notes/falasco2018-turing-information.md`).
6. Sowinski et al. 2023, PRX Life 1, 023003, and Brand et al. 2024,
   arXiv:2402.18465, for exactly how semantic information is measured by
   intervention and why the viability curve has a threshold.

7. Four leads supplied by the programme owner on 17 December, from a separate
   pass. They are unverified here: find each, confirm the citation, and read it.
   - Lee, Flack and Krakauer 2024: said to derive a relation between
     environmental persistence and optimal memory duration, and then to let
     organisms modify that persistence through niche construction. Described
     as a close theoretical neighbour. Read in full.
   - Czaczkes and colleagues: experiments in which ants combining route memory
     with pheromone trails did better than with either alone.
   - A recent reinforcement-learning preprint in which traces left in the
     environment let agents with fewer learned parameters match performance.
   - Work on the thermodynamics of cellular sensing showing that repeated
     measurements become correlated when taken faster than the medium renews.

If a full text cannot be reached, say so, read what can be reached, and label it.

## Questions to answer for each

- What exactly is the system, what is supplied by hand, and what arises by itself?
- What is measured, and by what intervention or control?
- Does persistence or spread depend on a record of the environment, and how do
  the authors establish that? Would the result survive removing the record
  while holding supply and cost fixed, and did they test it?
- Is free energy, work or entropy production accounted for?
- What do the authors say the model cannot do? Does it saturate, and why?
- For items 1 and 2: what would our function claim need to show that these do
  not? Answer as a list of specific measurements or controls.
- For item 3: what precisely is claimed about Shannon information and
  open-ended growth, under what definitions, and does it apply to predictive
  information held by a subsystem about its environment?
- For item 5: what would a thermodynamically consistent version of our working
  model need, and what does it cost in complexity?
- For item 7: what is known about when a record kept in the environment
  substitutes for internal memory, when it complements it, and when re-reading
  the environment costs more than remembering? For Lee, Flack and Krakauer:
  exactly what is derived, what is assumed about the organism, and whether the
  feedback they model makes memory grow, shrink or settle.

## Context to read first

`evolution_of_predictive_reach/README.md`, `programme/README.md`,
`log/known-results.md`, `literature/README.md` (its rules bind),
`literature/alerts.md` and the existing notes for these works.

## Deliver

On branch `lit/L002-closest-prior-art`, pushed, not merged:

- a full note for each work in `literature/notes/`, replacing or extending the
  existing note, with what was read stated honestly;
- `literature/requests/L002-closest-prior-art/report.md`, answering the
  questions above and ending with a table: for the function step, each thing
  already shown, by whom, and each thing not yet shown;
- updates to `literature/alerts.md` where a full read changes an entry.

## Budget and stop rule

Depth, not breadth. Do not start a new landscape search. One sitting. Edit
only files under `literature/`.
