---
key: bunin2025-minimal-evolution
citation: Bunin G., Rivoire O. "Evolutionary features in a minimal physical system: Diversity, selection, growth, inheritance, and adaptation." Proc. Natl. Acad. Sci. USA 122 (31), e2425753122 (2025; online 30 July 2025). arXiv:2411.03843 (v1 6 Nov 2024, whose title also lists "directionality"; v2 10 Jul 2025).
link: https://doi.org/10.1073/pnas.2425753122
type: peer-reviewed
read: full text. Published version: Results and Discussion in full, and the model section searched for specific points, from the PubMed Central copy (PMC12337336, main text only). arXiv v1: main text and all six appendices in full (PDF text; figures through captions only). arXiv v2 could not be downloaded (connection reset) and the publisher page refused the fetch; the SI of the published version was therefore read only in its v1 form.
checked: 2026-12-17 (L002; replaces the L001 note)
bears_on: [Q2.1, Q2.2, Q3.1, Q5, Q6.1, sustained accumulation, alert A1, alert C7]
---

## What it asks

What is the least physical machinery that shows features usually attributed
to evolving systems: many alternative states, selection among them, growth,
inheritance and dependence on the environment?

## What it shows and how

Source reports:

- **Microscopic model.** Four kinds of rigid elements, each in N specific
  types: a dimer that splits into a product A_i and a by-product, a catalyst
  C_i with two binding sites that lowers the barrier for the split, a
  binder B_i that sequesters A_i, and binding of A_i to the catalysts of a
  few other reactions, which blocks them. All steps are attachment and
  detachment with Arrhenius rates set by activation energies. The dimer,
  binder and catalyst are injected at constant rates and everything is
  diluted at a common rate (a chemostat). In the reduction the uncatalysed
  split is neglected and re-association of the products is switched off by
  taking its barrier infinite.
- **Reduced model.** A stated hierarchy of rates gives one equation per
  product: production proportional to the influx divided by one plus the
  summed excess of inhibiting neighbours over the binder level, minus
  dilution; plus diffusion and number-fluctuation noise (chemical Langevin
  equation, Euler-Maruyama integration). Default values: N = 50, inhibition
  strength 10, binder level 0.25, noise 0.1, random regular inhibition graph
  of degree 3, one-dimensional space with periodic boundaries, 10 or 100
  cells.
- **Directionality.** Starting from empty, the system moves over times far
  longer than any microscopic time (runs to 10^5) toward states with more
  active reactions ("productivity", the fraction active). For the well-mixed
  case at low noise and strong inhibition the authors derive why: a
  transition requires active products to fluctuate down, the probability of
  a transition is a fixed factor raised to the number of products that must
  switch off, and this gives jump dynamics obeying detailed balance with a
  stationary weight exponential in the number of active products divided by
  the squared noise. With unequal influxes the exponent becomes the sum of
  the influxes of the active reactions. The published text adds that,
  unlike the ecological model that inspired it, this model has no Lyapunov
  function, and that the well-mixed low-noise limit maps to a mean-field
  glass model whose aging accounts for inheritance and productivity rising
  together.
- **Diversity and selection.** For the graph used there are about
  4.8 x 10^5 stable states; 10^5 runs of length 100 on 10 cells reach on the
  order of 3000 distinct final states (Shannon diversity), weighted toward
  high productivity. The number of stable states grows as exp(0.26 N).
- **Competition.** Two evolved states placed in the two halves of the ring
  (5 x 10^4 trials): the outcome is usually a new state, but one much nearer
  to one competitor than to any other evolved state, and when the two
  differ in productivity the nearer one is almost always the more
  productive. The authors read productivity as a fitness.
- **Environment.** An environment is a fixed vector of influx rates, drawn
  uniformly between 0 and 1. A state evolved in environment 1 and a state
  evolved in environment 2, competed in environment 1 (10^3 trials): the
  outcome is very similar to the first and as dissimilar to the second as
  the two were to each other.
- **What the model is said not to need.** Autocatalysis, compartments,
  template replication, large molecules, enzyme-like catalysts, external
  cycling. The authors state that selection does not come from competition
  for the supplied substrates, which are never exhausted, but from the
  relative stability of states and, with limited diffusion, competition for
  space.
- **What the model is said not to do.** It is not open-ended and has no
  self-reference: the state space is large but fixed in advance and finite,
  the best productivity is reached in a long but finite time, and after
  that transitions continue without further adaptation. The authors sketch,
  without analysing, a variant in which two co-present products form a new
  catalyst and so add states.

What is supplied by hand (my reading): N-fold chemical specificity (the
authors call specificity critical and say it needs a minimal complexity,
suggesting short RNAs); the sparse reciprocal topology (they say some
asymmetry is tolerated); the rate hierarchy; uniform, constant injection;
the definition of a "state" by thresholding concentrations and of fitness by
counting active reactions.

Not in the paper (my reading): no entropy production, free-energy or work
accounting, although the microscopic model is built from activation energies
and is said to be usable for thermodynamics; no information measure between
state and environment; no time-varying environment (that is the 2026 paper).

## What it leaves open

Open-endedness and self-reference, named by the authors. Thermodynamic cost.
Whether the effective-equilibrium picture survives outside the low-noise,
strong-inhibition, well-mixed limit in which it is derived.

## What it means for us

Our reading:

- Base model for `rivoire2025-rd-adaptation`. A physics-alone example in
  which selection and a form of heredity arise without being assumed.
- The quantity that rises, the number of active reactions, is also the rate
  at which supplied substrate is converted, since each active reaction runs
  at its influx. So in a constant environment the favoured states are the
  ones that process more of the supply. But the authors are explicit that
  this is not competition for the supply, and the derivation shows why:
  more active reactions means more products that would all have to
  fluctuate down before the state can be left. It is a stability argument.
  For the programme this is a concrete case where "persists better" and
  "takes more free energy" coincide without the second causing the first,
  which is the confound alert C1 warns about.
- The authors' statement that adaptation stops when a fixed finite state
  space has been explored stands as read in full, and remains a clean
  baseline for saturation (alert C7).
