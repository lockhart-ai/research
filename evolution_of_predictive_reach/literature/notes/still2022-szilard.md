---
key: still2022-szilard
citation: Still S., Daimer D. "Partially observable Szilárd engines." New Journal of Physics 24, 073031 (2022).
link: https://doi.org/10.1088/1367-2630/ac6b30
type: peer-reviewed
read: full main text (Sections 1 to 8) and Appendices A and B of the arXiv version, arXiv:2103.15803v4 (24 August 2022). Appendices C to J were not read. The journal page was not opened.
checked: 2026-12-17
bears_on: [Q1.2, Q1.3, Q3.1, Q4.2, K05, K06, alert C3]
---

## What it asks

What do the memories that minimise an engine's dissipation look like when
the observer cannot see the variable that work extraction depends on?

## What it shows and how

What the paper states.

**Setting.** A Szilárd box whose divider is inserted at an angle. The
observer sees only the particle's x position; the relevant variable U is
which side of the divider is empty. Between x = -c/2 and c/2 (c is the
cotangent of the tilt angle) the position leaves U uncertain. The
available relevant information is ln 2 - c/2. Memory is a second
one-particle gas at temperature T; work is extracted at T' = tau T, the
temperatures being changed by isentropic compression and expansion. All
steps are quasi-static. This is the engine class of Still 2020.

**Results.**

- With p(m | x) given, the extraction protocol that leaves a residual
  volume equal to the inference error yields work kT' I[M; U] on average
  (Eq. 22, an equality for this quasi-static protocol and an upper bound
  on extractable work in general).
- Net average work output for the protocol is k(T' I[M; U] - T I[M; X])
  (Eq. 46). Maximising it over p(m | x) is the Information Bottleneck
  problem with trade-off tau (Eq. 47), equivalent to a rate-distortion
  problem with a relative-entropy distortion.
- The optimal memories are probabilistic assignments, not partitions of
  the x axis. Deterministic coarse grainings optimised over their
  boundaries are the end points of constrained, suboptimal branches.
- As tau rises the number of memory states used increases through
  discontinuous transitions. At tau = 1, and for any tilt, the optimum is a
  single state: store nothing and extract nothing. For c = 0.2 two states
  become worthwhile near tau = 1.2; for c = 1 the first transition is near
  tau = 3.
- Optimal memories trace a concave curve of relevant against total
  information, with local slope 1/tau, falling toward zero as the memory
  grows.
- Efficiency is 1 - I_mem / (tau I_rel). It stays below Carnot whenever
  the divider is tilted, by (1/tau) I_irrel / I_rel.
- A mechanism for a probabilistic memory is given: for each measured x,
  dividers are inserted into the memory box at positions set by
  p(m | x) and moved quasi-statically to positions set by p(m). The work
  is kT I[M; X] on average.

The paper states that a standard isothermal Szilárd engine can at best
recover what its memory costs, and has non-positive efficiency away from
the quasi-static limit.

## What it leaves open

Named by the paper: finite-time operation and the trade-off between power
and efficiency under partial observability; other constraints on the
observer. Not treated: how the optimal map would be found by anything
other than the numerical algorithm; the cost of whatever applies the
x-dependent memory protocol and the m-dependent extraction protocol.

## What it means for us

Our reading:

- **Compression is again the minimiser of a bound**, as in Still 2020, now
  with the optimal codes computed. Nothing here says a physical system
  would arrive at them. The authors frame the result as a way to automate
  the choice a designer would make.
- **External protocol.** The memory protocol is written as a function of
  the measured x, and the extraction protocol as a function of m. Both are
  applied from outside, quasi-statically.
- **Returns to memory diminish.** The concave curve with slope 1/tau means
  each added nat of memory buys less relevant information. At a fixed
  temperature ratio there is a finite best memory, and a larger one loses
  net work. This is a derived instance of the concavity that Q3.1 takes as
  a premise, for an optimum over probabilistic strategies, and it differs
  from the threshold-shaped curves in alert C3, which come from single
  families of interventions.
- **Bearing on K06.** Capacity growth through this channel is bounded at
  fixed tau. A larger memory becomes worthwhile only if the value of a
  relevant nat relative to the cost of a stored nat goes up, which here
  means a larger temperature ratio.
- **Bearing on Q4.2.** A general result on why a compact representation
  pays is present, in the sense above. It concerns one observable and one
  relevant variable in a fixed geometry. It says nothing about coverage of
  more of an environment per bit.
