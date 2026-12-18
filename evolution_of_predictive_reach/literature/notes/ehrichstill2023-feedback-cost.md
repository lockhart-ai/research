---
key: ehrichstill2023-feedback-cost
citation: Ehrich J., Still S., Sivak D. A. "Energetic cost of feedback control." Physical Review Research 5, 023080 (2023).
link: https://doi.org/10.1103/PhysRevResearch.5.023080
type: peer-reviewed
read: Sections I, II, III A to D, IV and V of the arXiv version, arXiv:2206.10793v2 (3 May 2023). Section III E was read in part and the appendices were not read.
checked: 2026-12-17
bears_on: [Q1.2, Q1.3, K11, K13]
---

Not to be confused with the guide's key `ehrich2023`, which is the review
by Ehrich and Sivak (`ehrich2023-autonomous-flows.md`).

## What it asks

When the controller that applies feedback is itself a physical system
coupled to what it controls, what is the least work needed to run it?

## What it shows and how

What the paper states.

**Setting.** A controlled system X in a heat bath and a controller Z,
coupled through a potential. They update in alternation: X relaxes while Z
is held nearly fixed, then Z updates quickly while X barely moves. This
alternation needs a large separation of timescales, obtained by switching
the controller's mobility between a low and a high value. An external
experimenter supplies a pre-set schedule for the control potential and
the mobility, and does not need to know the system's state.

**Results.**

- Work on the joint system splits into an "apparent" work, which is what
  would be counted if Z were an external parameter, and an additional
  work needed to move the controller.
- Bound (Eq. 12): the average additional work per cycle is at least kT
  times the drop in the controller's conditional entropy given the
  system, H[Z_{k-1} | X_k] - H[Z_k | X_k]. All of it is dissipated as
  heat.
- Summed over a run (Eq. 14), the additional work is at least the total
  non-predictive information the controller keeps about the system, minus
  the overall gain in precision. A controller that anticipates the next
  system state better needs less.
- The bound is reached by a specified protocol that changes the control
  potential quasi-statically within the short update window.
- Example: a trap that is recentred on a Brownian particle. In every case
  shown the extracted work is more than offset by the minimum controller
  work, and the two balance only when feedback changes nothing.

The discussion says that the update rule is taken as given; that rules
depending on the previous controller state, which carry memory, are
connected to the information bottleneck family; and that the timescale
separation needed in practice is surprisingly large.

## What it leaves open

Named by the paper: optimising the update rule; the cost of fast control;
whether switching the controller's mobility has a cost of its own;
time-dependent relaxation potentials.

## What it means for us

Our reading:

- This is the 2012 result turned round, with the controller as the system
  that holds memory and the controlled particle as its signal, and with
  feedback from one to the other. The nostalgia term keeps its role as a
  lower bound on what the memory-holder must be paid.
- It removes the experimenter from measurement and decision, and keeps an
  external clock and schedule. It is therefore partway between an applied
  protocol and a free-running system. The manuscript's realisation (K11)
  stands at the same point.
- It confirms from an explicit mechanism that an engine and its controller
  at one temperature do not yield net work.
