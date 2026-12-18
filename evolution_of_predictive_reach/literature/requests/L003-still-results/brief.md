---
id: L003
date: 2026-12-17
type: specific question
status: planned
---

# Literature request L003: Still's results, and an index of the reference guide

## Purpose

Two jobs.

**A. Susanne Still's line of results, in depth.** The programme started from
Still et al. 2012. We need an exact account of what that line of work
establishes, under which assumptions, and what it does and does not imply for
a self-organised subsystem with no external controller.

**B. An index of the reference guide.** The programme owner's reference guide
(`literature/sources/predictive_reach_reference_guide_v2.0_2026-12-17.pdf`,
101 works, each with a use and a check) is the bibliography of record. Turn it
into a searchable index and reconcile it with the L001 map.

## Part A: works to read in full

- Still, Sivak, Bell and Crooks 2012, "Thermodynamics of prediction",
  Phys. Rev. Lett. 109, 120604.
- Still 2020, "Thermodynamic cost and benefit of memory",
  Phys. Rev. Lett. 124, 050601.
- Still and Daimer 2022, "Partially observable Szilard engines",
  New J. Phys. 24, 073031.
- Still 2009, "Information-theoretic approach to interactive learning",
  EPL 85, 28005.
- Any later work by Still and co-authors on the thermodynamics of memory,
  prediction, observers or learning that you can find and reach.
- Work that tests, extends or criticises these results, including experiments.

## Part A: questions to answer

1. For each paper: the exact result, the setting, and every assumption it
   rests on. Which statements are equalities, which are bounds, and over which
   part of a protocol does each hold?
2. Which results need an external experimenter or protocol, and which hold for
   a free-running system? L001 found reported limits on free-running devices
   (entry C2 in `literature/alerts.md`). How do they bear on Still's results?
3. Does any result give a physical reason to retain only predictive
   information, so that compression follows from thermodynamics and need not be
   assumed? State exactly what is derived. This bears on leaf 4.2 of the
   programme (why a general representation might pay) and leaf 1.3 (what
   predictive capacity costs).
4. Does any result address a learner whose actions change its environment?
5. What do these results leave open that the programme's root question needs:
   spontaneous formation of the predictive subsystem, use of the saving, and
   growth of capacity?
6. `log/known-results.md` lists what the July 2026 manuscript took from Still
   2012 (K04 to K06, K11, K12) and what it found (K06: growing memory along
   with prediction removes the direct Still benefit). Check each of those
   entries against the papers. Say whether Still's later papers change, extend
   or contradict any of them. The manuscript is at
   `legacy/july-2026-manuscript/`.

## Part B: the index

- Write `literature/bibliography.md`: one row per work in the guide, with its
  citation key as given in the guide, the reference, the DOI or link, the
  guide's "use" and "check" lines paraphrased briefly, and the part of the
  root question or leaf it bears on.
- Mark which works already have a note in `literature/notes/` or appear in
  `literature/map.md`, and which appear in neither.
- List works that the L001 map relies on but the guide lacks.
- The guide also lists eighteen project entries (p01 to p17 and the charter)
  describing earlier drafts and models. List them in
  `literature/project-history.md` with the one-line description the guide
  gives. Do not guess at their contents: the files themselves are not in this
  repository.

Do not re-verify all 101 works. Take the guide's citation details as given,
and flag any that look wrong.

## Context to read first

`evolution_of_predictive_reach/README.md`, `programme/README.md`,
`log/known-results.md`, `literature/README.md` (its rules bind),
`literature/map.md`, `literature/alerts.md`.

## Deliver

On branch `lit/L003-still-results`, pushed, not merged:

- a full note for each Part A work in `literature/notes/`;
- `literature/bibliography.md` and `literature/project-history.md`;
- `literature/requests/L003-still-results/report.md`, answering the Part A
  questions in order, then summarising Part B;
- new entries in `literature/alerts.md` if anything constrains or pre-empts a plan.

## Budget and stop rule

Part A first and in depth. One sitting. Edit only files under `literature/`.
