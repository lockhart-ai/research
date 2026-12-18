---
id: L001
date: 2026-12-17
type: landscape
status: planned
---

# Literature request L001: landscape for the root question

## Purpose

Map what is already known around the programme's root question, so that we
know which parts are established, which are open, and whether anything we plan
has been done.

Root question: can a system held out of equilibrium by a sustained supply of
free energy spontaneously give rise to persistent subsystems that acquire
information about the future of their environment, use it to capture free
energy, and go on acquiring more?

## Priorities, in order

1. **Prior art on the root itself.** Has anyone asked or answered this, in whole
   or in part? In particular: has anyone shown self-organised subsystems whose
   persistence depends on information they hold about their environment, with
   no designed agent, objective or heredity?
2. **Prior art on what we are about to do.** Iteration I001 measures memory and
   predictive information held by reaction-diffusion spots (Gray-Scott type)
   under a time-varying feed, and the record their depletion leaves in the
   environment. The next iteration asks whether a subsystem's persistence
   depends on such information. Has either been measured?
3. **The landscape**, by part of the root:
   - **Acquisition**: driven matter that retains information about its drive;
     memory formation in matter; physical learning; dissipative adaptation.
   - **Function**: semantic information and viability; information engines that
     run without an external controller; measured cases where information
     about the environment sustains a nonequilibrium structure.
   - **Cost**: the thermodynamic cost of sensing, memory, prediction and
     learning; trade-offs between energy, speed and accuracy.
   - **Self-reinforcement**: open-ended evolution; feedback between a system
     and the environment it alters; conditions under which information
     processing capacity grows instead of saturating.
   - **Records in the environment**: stigmergy, self-generated gradients,
     ecological inheritance, information flow in coupled systems.
   - **Generalisation**: compression and predictive sufficiency; why general
     representations pay; measures of how much of an environment a record covers.
   - **Thermodynamically consistent reaction-diffusion**: entropy production
     and information in chemical patterns, and reversible versions of the
     standard models, since our working model is not yet consistent.
4. **One open conjecture** (P06 in `log/principles.md`): any known relationship
   between semantic information and functional information.

## Context to read first

- `evolution_of_predictive_reach/README.md`
- `programme/README.md` and, if present, the dated programme snapshot
- `log/principles.md`, `log/dead-ends.md`, `log/decisions.md`
- `literature/README.md`, and follow its rules

The programme document's table of neighbouring work already names: Still et
al. 2012; Boyd, Mandal and Crutchfield 2017; Boyd, Crutchfield and Gu 2022;
Kolchinsky and Wolpert 2018; England 2013; Zhong et al. 2021; Chvykov et al.
2021; Laland et al. 2016; Friston 2013; Szathmary and Maynard Smith 1995;
Wong et al. 2023; Seoane and Sole 2018, 2023; Tweedy et al. 2016; Cremer et
al. 2019; Still 2009; Theraulaz and Bonabeau 1999. Do not spend effort
re-summarising these. Go beyond them: what cites them, what they missed, and
what contradicts them.

## Deliver

On branch `lit/L001-landscape`, pushed, not merged:

- `literature/alerts.md`: prior-art alerts first, each with what it bears on.
  If there are none, say what was searched to establish that.
- `literature/map.md`: for each area above, the few works that matter most,
  what is established, what is open, and how it bears on the programme.
- `literature/notes/`: a note for each of the most important works, in the
  format given in `literature/README.md`.
- `literature/leads.md`: works found but not yet read.
- `literature/requests/L001-landscape/report.md`: what was searched, what was
  found, what could not be reached, and the questions the literature raises
  for us.

## Budget and stop rule

Breadth first, then depth on priorities 1 and 2. One sitting. Stop when new
searches return mostly works already listed. Do not edit `programme/`, `log/`,
`iterations/` or `models/`.
