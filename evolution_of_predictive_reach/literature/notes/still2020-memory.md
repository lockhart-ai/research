---
key: still2020-memory
citation: Still S. "Thermodynamic cost and benefit of memory." Physical Review Letters 124, 050601 (2020).
link: https://doi.org/10.1103/PhysRevLett.124.050601
type: peer-reviewed
read: full text of the arXiv version, arXiv:1705.00612v3 (3 October 2019). The journal page was not opened.
checked: 2026-12-17
bears_on: [Q1.2, Q1.3, Q1.4, Q3.1, Q4.2, K04, K05, K06, K11, P05]
---

## What it asks

An observer that can see only part of a system must choose what to store.
Can a rule for that choice be derived from a physical limit instead of
being assumed?

## What it shows and how

What the paper states, in its notation.

**Setting and assumptions.** A cyclic information engine with three
parts: a system with microstate Z; an agent that turns a measurement into
a stable memory M; and a given work-extraction device.

1. Z splits two ways: into observable and unobservable parts (X, X-bar),
   and into the part Y that can be manipulated and is predictable, and the
   rest. Y is fixed by the work-extraction device. It is the "relevant"
   variable.
2. Memory is formed by a protocol that changes external control parameters
   on the memory, as a function of the observed data, at temperature T.
   The map is p(m | x) and does not depend on the unobserved part.
3. Work is extracted by a protocol chosen as a function of the memory
   state, at temperature T', after which memory and system share no
   exploitable correlation.
4. The system is then prepared for the next cycle by a step that is the
   same every time. At the start of a cycle the old memory is uncorrelated
   with the new system state. The memory is not reset.
5. None of the operations changes the marginal distributions of Z, X, Y or
   M.
6. Temperature changes preserve the memory-system correlation and bring no
   net heat.

**Results.** With I_mem = I[M; X], I_rel = I[M; Y] and
I_irrel = I_mem - I_rel = I[M; X | Y] >= 0:

| # | Statement | Kind | Holds over |
| --- | --- | --- | --- |
| R1 | -Q_M >= kT I_mem (Eq. 5) | bound | the memory-making step |
| R2 | Q_E <= kT' I_rel (Eq. 6) | bound | the work-extraction step |
| R3 | -Q >= kT I_irrel >= 0 (Eq. 7) | bound | one full cycle, single temperature |
| R4 | -Q >= k (T I_mem - T' I_rel) (Eq. 8) | bound | one full cycle, two temperatures |
| R5 | efficiency = 1 - T I_mem / (T' I_rel) = Carnot - (T/T') I_irrel / I_rel (Eq. 11) | equality for the saturating cycle | the Szilard-Carnot cycle given in the paper |
| R6 | minimising the right side of R4 over p(m | x) is the problem min I[M; X] - (T'/T) I[M; Y] (Eqs. 9, 10) | equivalence of optimisation problems | fixed p(x, y), T, T' |

R1 and R2 each come from the second law applied to a generalised free
energy of the joint memory-system state. R4 is saturated, in the
quasi-static limit, by a cycle given explicitly (isentropic compression,
isothermal extraction leaving an optimised residual volume, isentropic
expansion). R6 is the Information Bottleneck problem, with the temperature
ratio as its trade-off parameter.

The paper states that an engine at one temperature can at best recover the
energy needed to run its memory, and that net work output is non-negative
only when I_rel / I_mem >= T / T'. A worked example (a Szilard box with
excluded regions) shows a three-state memory that extracts more work than
a two-state one but dissipates more at equal temperature (about 0.64 kT
against 0.45 kT), and becomes worthwhile only above a temperature ratio of
about 1.85.

## What it leaves open

Named by the paper: speed, accuracy and robustness limits and their
trade-offs; quantum systems; single-shot quantities. Not treated: who or
what applies the memory-making and work-extraction protocols and at what
cost; correlations across cycles; any change to the system caused by the
agent that lasts beyond a cycle.

## What it means for us

Our reading:

- **What is derived about compression, exactly.** Derived: that the
  strategy-dependent lower bound on a cycle's dissipation is
  k(T I_mem - T' I_rel), and therefore that the map minimising this bound
  solves the Information Bottleneck with trade-off T'/T. Not derived: that
  any physical system minimises the bound. That is a choice put in by
  hand (the paper calls it a strategy to be found). The derivation also
  assumes the bound can be reached for every map, that storing
  information costs nothing beyond kT I_mem, and that the relevant
  variable is fixed in advance by a given extraction device.
- **At equal temperatures the optimum is degenerate.** I_mem - I_rel is
  smallest at zero for no memory at all, and also for any memory holding
  only relevant information. Where the observable is only partly
  informative, the second option does not exist and the optimum is to
  store nothing (shown for the tilted-divider engine in
  `still2022-szilard.md`). So the bound gives a reason to drop irrelevant
  information from an existing memory. It gives a reason to have a memory
  only when T' > T.
- **External protocol.** Every step is an externally applied protocol, and
  the cycle is clocked. The bounds are second-law statements and would
  hold for any mechanism; reaching them needs quasi-static control.
- **"Predictive" here means inference within a cycle**, from X at the time
  of measurement to Y at the time of extraction. Cycles are independent
  by assumption, so nothing is carried forward.

**Bearing on `log/known-results.md`.**

- K04: extended, not contradicted. The 2012 nostalgia is the case where
  the relevant variable is the next signal value and T' = T. The 2020
  bound is on heat over a closed cycle that includes forming the memory.
- K05: consistent and sharper. At one temperature the whole cycle cannot
  return more than the memory costs, so lower dissipation is a smaller
  loss and never a net gain.
- K06: consistent, with an addition. A fully relevant added nat costs at
  least kT and returns at most kT', so it breaks even at T' = T (no
  direct benefit, as K06 says) and pays k(T' - T) when extraction is
  hotter than memory. In the manuscript's terms that is the harvesting
  term, now with a bound on its size.
- K11: the manuscript's reversible net cycle cost per slot, (m - q)/beta,
  has the same form as R3 with I_mem = m and I_rel = q. Reading the
  manuscript's cycle as saturating R3 is ours and was not checked
  formally. It implies that every slot, predictive or not, is a net
  consumer, which the manuscript also says.
