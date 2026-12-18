---
id: L004
date: 2026-12-17
type: specific question
status: reported
---

# Literature request L004: reads bearing on self-reinforcement and function

## Purpose

The knowledge files for sections 1 to 3 (`knowledge/Q1.*.md`, `Q2.*.md`,
`Q3.*.md`) list works that were needed and not read. This request reads the
ones that bear on the programme's central open problem: why accumulation of
predictive information would continue instead of saturating, and what a
self-organised subsystem would need in order to gain from information at all.

## Questions, with the works to read for each

1. **Can exploitation generate further opportunities without a prescribed
   sequence?**
   - Seoane and Sole 2018 and 2023. Local copies:
     `/mnt/user-data/uploads/8fa4a89d-rsos172221.pdf` and
     `/mnt/user-data/uploads/84123dc6-1910.14339` (a PDF without an extension).
   - Consumer-resource models with cross-feeding, in which consumers release
     by-products that open niches for others. Two unverified leads from an
     agent's memory: Goldford et al. 2018 and Marsland et al. 2019. Find them,
     confirm the citations, and read them. What is prescribed (for example the
     matrix of by-products), what arises, and does any of it require information?
   - Tweedy et al. 2016 and Cremer et al. 2019 on self-generated gradients, in
     full: does a consumer's own depletion create information that it then
     uses, and what advantage is measured?
   - Tagkopoulos et al. 2008 and Mitchell et al. 2009: does learning one
     regularity change the value of learning a second?
2. **What shape is the return against bits?** The sources give linear
   (KL05), threshold (alert C3) and concave (programme leaf 3.1). Read Moffett
   and Eckford 2022 and Tottori and Kobayashi 2025, and re-read the relevant
   parts of Sowinski et al. 2023 and Brand et al. 2024. State under which
   assumptions each shape arises and whether they are consistent.
3. **What replaces a temperature difference under chemical driving?** KL01
   says that at one temperature information cannot return more than it costs,
   and that net gain needs two sources of fluctuation. Our working model is
   isothermal and chemically driven. Read Leighton, Ehrich and Sivak 2024 in
   full, the unread sections of Ehrich and Sivak 2023, and Penocchio et al.
   2022 on information thermodynamics of chemical reaction networks. Find any
   result on information engines driven by two chemical reservoirs. State
   exactly what the two sources are in such a system.
4. **Does a cost of memory change the feedback found by Lee, Flack and
   Krakauer 2024?** Read the supplement if it can be reached.

## Context to read first

`README.md`, `programme/README.md`, `log/known-results.md`,
`literature/README.md` (its rules bind), `literature/alerts.md`, and the
knowledge files `Q1.1.md`, `Q1.2.md`, `Q3.1.md`, `Q3.2.md`, `Q3.3.md`.

## Deliver

On branch `lit/L004-self-reinforcement-reads`, pushed, not merged: a note per
work in `literature/notes/`; `literature/requests/L004-self-reinforcement-reads/report.md`
answering the four questions in order; new alert entries, numbered from A8 and
C15, if anything pre-empts or constrains a plan.

## Budget and stop rule

One sitting. Depth on questions 1 and 3. Edit only files under `literature/`.
