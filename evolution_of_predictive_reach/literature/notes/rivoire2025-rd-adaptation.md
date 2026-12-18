---
key: rivoire2025-rd-adaptation
citation: Rivoire O., Bunin G. "Learning to outgrow the competition: reaction-diffusion systems that adapt to time-dependent environments." arXiv:2512.01007 (v1 30 Nov 2025 under the title "Adaptation to time-varying environments in a reaction-diffusion model"; v2 14 Aug 2026).
link: https://arxiv.org/abs/2512.01007
type: preprint
read: full text (v2 PDF, main text and Methods; figures not inspected, supplementary derivations skimmed)
checked: 2026-12-17
bears_on: [Q2.1, Q2.2, Q1.2, Q3.1, Q4.2, I001, next iteration (function), Q6.1]
---

## What it asks

Whether adaptation to a time-varying environment, in the biological sense of
a reproductive advantage in the environment experienced, can arise in a
simple nonequilibrium chemical system that was not designed to learn or to
replicate, and that has not been through evolution.

## What it shows and how

Source reports:

- **Model.** N chemical products, each made from its own supplied reactant,
  coupled by sparse reciprocal inhibition (a random regular graph, three
  inhibitory partners each, N = 50 in the figures). With all reactants
  supplied the well-mixed system has exponentially many stable steady states
  (independent sets of the inhibition graph). At low noise the dynamics are
  reduced to binary variables with an effective energy and an effective
  temperature set by reactor volume, simulated by kinetic Monte Carlo. Space
  is a one-dimensional chain of reactors coupled by diffusion.
- **Environment.** Reactant influxes are switched off and on one at a time in
  a fixed order (an "environmental sequence"), repeated periodically. The
  switching interval is long enough for relaxation to the nearest stable
  state and short compared with full relaxation.
- **Definition of adaptation.** Two-stage protocol fixed before the result:
  train one copy under sequence 1 and one under sequence 2; seed half of a
  coupled system with each final state; run under sequence 1. The system is
  called adapted if the half seeded with the other state ends up more similar
  to the state trained under sequence 1.
- **Encoding.** At zero noise the final state is a function of the sequence
  for long sequences, the number of distinct final states grows
  exponentially with N, and similar sequences map to similar states. For
  shorter sequences the system settles into one of many state-cycles.
- **Results.** The trained state wins the competition in nearly all cases
  against a state trained on an unrelated sequence, and still wins when the
  two sequences differ only in their early steps or by a few swaps. An older
  state from the same trajectory beats a younger one (improvement with
  repeated exposure). A state trained on one variant of a master sequence
  has an advantage under a different variant of the same master sequence
  (their test of generalisation). Adaptation appears in a single well-mixed
  reactor with no competition during training; spatial coupling during
  training improves it further; coupling to an already adapted neighbour
  speeds it up for a limited time.
- **Not designed.** The authors state that the model has no objective
  function, no separation into units and weights, and no supervision. The
  inhibition network is random.
- The companion paper (note `bunin2025-minimal-evolution`) derives the
  reaction scheme from rigid building blocks that bind and unbind thermally.

Not in the paper (my reading of the text): no mutual information, predictive
information or other information-theoretic quantity is computed; "encoding"
is shown by Hamming distances between states. No entropy production or free
energy accounting is given in this paper. Tests are on the same periodic
sequence or close variants, so what is shown is retention of a repeated
past; a forecast of a future that differs from the past is not separated
from that. The "adaptive advantage" is spatial expansion of a composition at
a neighbour's expense; the text I read does not report whether the winning
state captures more of the supply (has more active reactions) than the
loser.

## What it leaves open

The source's own discussion contrasts the model with disordered materials
(memory without reproduction) and designed replicators (replication without
stimulus-specific response), and presents the coupling of the two as the
contribution. It does not address thermodynamic cost, how much of the
environment's structure is captured per state variable, or whether the
process continues beyond the finite state space (the companion paper says it
does not: see that note).

## What it means for us

Our reading, not the source's:

- This is the closest prior art found to the programme's acquisition and
  function steps taken together: a driven reaction-diffusion system, a
  time-varying supply, no designed learner, and a pre-specified test in
  which a state's spatial persistence under an environment depends on the
  record of that environment it carries.
- It differs from I001 in model (multistable inhibition network on a chain
  of reactors, binary reduction; not Gray-Scott spots), in observable
  (competition outcome and Hamming distance; not predictive information),
  and in having no analysis of the trace left in the environment.
- It differs from the function target as the programme states it in that
  the dependence of persistence on the record is shown by competition, not
  by an intervention that removes the record's correlation with the
  environment while keeping supply and costs, and free energy capture is not
  measured.
- The programme's statement that function is "open for self-organised
  subsystems" should be read against this paper before I001 is scoped.
