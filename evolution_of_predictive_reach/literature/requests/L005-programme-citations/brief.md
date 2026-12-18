---
id: L005
date: 2026-12-17
type: specific question
status: planned
---

# Literature request L005: are the programme's own citations accurate?

## Purpose

The programme document (`programme/2026-12-17-programme.md`) cites works that
nobody on this project has read in full. The knowledge files flag this for
leaf 6.2 in particular, where none of the seven citations has been read, and
note that the square-root relation the programme states for E. coli is not
confirmed by any note. This request checks the programme's statements against
their sources.

## What to check

For each statement in the programme that rests on a cited work, find the
work, read the relevant part, and give the statement one status: accurate,
accurate with a condition the programme omits, needs rewording (say how), or
not supported.

Priority order:

1. **Leaf 6.2, measured in living systems.** Mattingly et al. 2021 and 2026
   (exactly what relation between climbing speed and information rate is
   reported, over what range, and how close cells come to the bound); Ni et
   al. 2020; Woelfle et al. 2004; Lopez Garcia de Lomana et al. 2017; Mahilkar
   et al. 2022; Mitchell et al. 2009.
2. **Acquisition.** England 2013; Zhong et al. 2021; Chvykov et al. 2021. Then
   the disputed sign in alert C1: read the results of Gold and England 2019,
   Kachman, Owen and England 2017 and Horowitz and England 2017, and say
   whether matter adapted to a drive absorbs more work from it, less, or
   either depending on a stated condition.
3. **The cost of prediction (leaf 1.3).** Lan et al. 2012; Barato et al. 2013;
   the disagreement over the learning rate (Barato and colleagues against
   Brittain and colleagues 2017); Govern and ten Wolde 2014 on correlated
   measurements. Also search for any result on the power needed to hold a
   record reliably as a function of its lifetime and error rate, which the
   knowledge files say is absent from our sources.
4. **Compression and reach (leaf 4.2).** Bialek et al. 2001 (the scaling
   claimed); Still, Crutchfield and Ellison 2010; Creutzig, Globerson and
   Tishby 2009; Shalizi and Crutchfield 2001.
5. **The frontier (leaf 4.1).** Roberts 2013 (the theorem as stated); McShea
   1994; Knoll and Bambach 2000.
6. **Local copies to use:** Boyd, Mandal and Crutchfield 2017 at
   `/mnt/user-data/uploads/f04272bb-tom.pdf`; Wong et al. 2023 at
   `/mnt/user-data/uploads/4e8e1f02-pnas.2310223120` (a PDF without an
   extension).
7. **A method question for `lib/`:** what the estimation literature says about
   bias of mutual information estimates near the entropy ceiling, and which
   corrections apply. One paragraph with sources is enough.

## Context to read first

`README.md`, `programme/2026-12-17-programme.md` (all of it: you are checking
its statements), `literature/README.md` (its rules bind),
`literature/bibliography.md`, `literature/alerts.md`, and `knowledge/Q6.2.md`,
`Q1.3.md`, `Q4.1.md`, `Q4.2.md`.

## Deliver

On branch `lit/L005-programme-citations`, pushed, not merged: a note per work
read in `literature/notes/`; and
`literature/requests/L005-programme-citations/report.md` containing a table
with one row per programme statement checked (the statement, its leaf, the
source, how the source was read, the status, and a proposed rewording where
one is needed), followed by the answers on the C1 sign, the cost of holding a
record and estimator bias. Do not edit the programme: report only.

## Budget and stop rule

One sitting. Priorities 1 to 3 in depth; the rest as time allows, and say
what was not reached. Edit only files under `literature/`.
