---
key: martin2026-artifacts-memory
citation: Martin J. D., Mince F., Saleh E., Pajak A. "Artifacts as memory beyond the agent boundary." arXiv:2604.08756 (v1 9 Apr 2026).
link: https://arxiv.org/abs/2604.08756
type: preprint
read: full main text of v1 (PDF text, sections 1 to 7; figures through captions). The supplement (proofs, statistical tables, experimental details) was not read.
checked: 2026-12-17 (L002; new note). The programme owner's lead named no authors or title; this is the best match found (traces in the environment, agents with fewer learned parameters matching performance). Two other candidates were seen as arXiv abstracts only and set aside - see `leads.md`.
bears_on: [D004, environmental records, Q0.1]
---

## What it asks

Can the idea that an environment serves as an agent's memory be made
precise in reinforcement learning, and does it show up in learning agents?

## What it shows and how

Source reports:

- **Definitions.** An artifact is an observation whose occurrence
  guarantees that some other, specific observation occurred earlier. An
  agent externalises memory if, to reach a given performance, it needs
  more internal capacity in a copy of the environment with the artifacts
  noised out than in the original. Capacity is the number of learnable
  value-function parameters; the difference in capacity bounds the memory
  externalised.
- **Theorem.** A history containing an artifact can be shortened by one
  observation without changing its mutual information with the next
  observation. Certainty is required; the authors list the stochastic case
  as future work.
- **Experiments.** Navigation to a hidden goal on a 13 x 13 grid with local
  image observations and a sparse reward; linear Q-learning with 16 to 576
  weights per action and small deep Q-networks; 30 seeds; one-sided tests
  at the 0.05 level. With the shortest path drawn on the floor, a linear
  agent with 16 weights out-earns one with 64 weights and no path, and
  agents below 256 weights reach the goal only when the path is visible.
  A slightly longer path, a random path, a misleading path and unrelated
  landmarks also help in some comparisons, which the authors use to argue
  that the agents are not merely following a line. When the path is laid
  down by the agent's own movement and fades with time, the criterion is
  met at one capacity (256), and more weakly at another; deep Q-networks
  could not learn in that non-stationary setting.
- The agents are given no incentive to read or write the trail; the
  authors call the effect unintentional.

## What it leaves open

Partial, noisy artifacts; artifacts that encode actions; costs of writing;
more than one agent; any cost of reading.

## What it means for us

Our reading:

- It supplies an operational test for "the environment holds part of the
  memory" that does not depend on interpreting the agent: match
  performance, compare internal capacity with and without the record. The
  ablation (noise out the record, keep everything else) has the same shape
  as K12. For a self-organised subsystem the analogue of capacity would
  have to be defined first.
- Substitution is shown most cleanly for a record placed by the
  experimenter. For the self-written, fading record, which is the case
  closest to a depletion trail, the evidence is one significant comparison.
- Nothing here bears on prediction or on persistence of the agent.
