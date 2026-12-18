---
key: tottori2025-resource-transitions
citation: Tottori T., Kobayashi T. J. "Resource limitations induce phase transitions in biological information processing." Phys. Rev. Research 7, L042012 (2025). Preprint arXiv:2409.14002.
link: https://doi.org/10.1103/nz4j-tyv1
type: peer-reviewed (the version read is the preprint)
read: arXiv v1 (21 September 2024), from the arXiv HTML page: the estimation part in full and the set-up of the control extension; the end of the control section and the closing discussion in part; figures through captions. The derivations are in a companion paper, not read. The journal reference is from the reference guide; a search listing shows the same title at the journal, which settles the identification that `knowledge/Q3.1.md` left open, but the journal page was not opened and differences from v1 are unknown. Guide key `tottori2025`.
checked: 2026-12-18 (L004; new note)
bears_on: [Q3.1, Q3.3, K09, P05, X02, alert C13, alert C3]
---

## What it asks

As the resources available for information processing grow, does the
optimal strategy change gradually or in jumps?

## What it shows and how

Source reports:

- **Model.** An environmental variable following an Ornstein-Uhlenbeck
  process; a noisy instantaneous observation of it; one internal memory
  variable with its own intrinsic noise, driven by a control that may
  depend on the observation and on the memory. The objective is the
  time-averaged squared estimation error plus a quadratic cost on the
  control of the memory. Everything is linear and quadratic by design, to
  exclude other sources of abrupt behaviour.
- **Two strategies.** In one, the memory ignores the observations and the
  estimate uses only the current observation. In the other, the memory
  accumulates observations and the estimate uses both.
- **Result.** As observation noise increases, the memory-using solution
  appears abruptly as a second stationary point while the memoryless one
  is still the best; further on the two exchange rank. The same happens as
  the memory's intrinsic noise or its control cost is lowered. Above a
  critical intrinsic noise memory is never used. At fixed intrinsic noise
  memory is used only for an intermediate range of observation noise, so
  that making the sensor either better or worse can switch memory off.
  The boundaries collapse when plotted against one combination of the
  error weight, the control cost and the intrinsic noise.
- **Authors' inference.** Small changes away from the memoryless strategy
  give no advantage even where it is no longer the best, so reaching the
  memory-using strategy would need a large change, and evolution of the
  strategy would be punctuated and could go backward.
- **Extension.** The same jumps in a target-tracking problem in which the
  agent also controls its position.

## What it leaves open

Any evolutionary dynamics: the inference above is from the shape of the
objective. A physical basis for the cost of controlling memory. More than
one memory variable.

## What it means for us

Our reading:

- **The curve of return is continuous; the strategy is not.** The best
  value of the objective is the lower of two branches, so it has a kink
  where they cross, while the amount of memory used jumps from zero to a
  finite value. This is consistent with a concave optimal return (alert
  C13 reports the same for the number of memory states in Still's engine)
  and is a statement about which design is optimal, not about return
  against bits along one design.
- **It bears on accumulation more than on value.** Between the appearance
  of the memory-using solution and the point where it wins, and for some
  way beyond, the memoryless strategy is a local optimum. A system that
  improves by small steps stays there. This is the same obstacle as the
  valley of legacy dead end X02, derived here from an optimal-control
  problem with nothing put in to cause it. Leaf 3.1's open item "no route
  from a viable predecessor to an abruptly different optimum" is given a
  concrete instance.
- **More resource does not always mean more memory.** A better sensor can
  make memory worthless. A smooth law such as K09's, in which retained
  predictive information rises continuously with the return number, is not
  what this model's optimum does.
- The agent, the objective and the optimisation are postulated. Nothing
  here says a self-organised subsystem follows the optimum.
