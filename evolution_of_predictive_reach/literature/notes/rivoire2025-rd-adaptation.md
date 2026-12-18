---
key: rivoire2025-rd-adaptation
citation: Rivoire O., Bunin G. "Learning to outgrow the competition: Reaction-diffusion systems that adapt to time-dependent environments." Proc. Natl. Acad. Sci. USA 123 (35), e2605428123 (2026; online 24 August 2026). Preprint arXiv:2512.01007 (v1 30 Nov 2025, v2 14 Aug 2026).
link: https://doi.org/10.1073/pnas.2605428123 (preprint https://arxiv.org/abs/2512.01007)
type: peer-reviewed (since August 2026; what was read is the preprint)
read: full text of arXiv v2 (PDF text, 17 pages: main text, Methods, figure captions, reference list) and, for comparison, the title, abstract, parameter passages and conclusion of arXiv v1. Figures were read through their captions only; curves were not inspected. The PNAS version was not opened (publisher page refused the fetch; PubMed Central holds the record PMC13535107 but returned no full text). The PubMed abstract of the PNAS article is word for word the v2 abstract.
checked: 2026-12-17 (L002; replaces the L001 note)
bears_on: [Q2.1, Q2.2, Q1.2, Q3.1, Q4.2, I001, next iteration (function), Q6.1, alert A1, alert C7]
---

## Bibliographic record (resolved in L002)

- **Current title.** "Learning to outgrow the competition: reaction-diffusion
  systems that adapt to time-dependent environments." This is the title of
  arXiv v2 and of the PNAS article.
- **Version history.** v1, 30 November 2025, titled "Adaptation to
  time-varying environments in a reaction-diffusion model" (13 pages, numbered
  sections, a long concluding discussion). v2, 14 August 2026, retitled,
  rewritten in PNAS style with a Methods section (17 pages). The arXiv record
  returned by the arXiv API on 17 December 2026 lists v2 as the latest
  version. Published in PNAS volume 123, issue 35, article e2605428123,
  online 24 August 2026 (PubMed record PMID 42636364).
- **Why two titles were seen.** A fetch of the arXiv abstract page on
  17 December returned a stored copy of the v1 page, with the v1 title and
  abstract. Two further fetches of the v2 abstract page were refused by the
  fetch service's rate limit, so the submission-history block of the page
  itself was not read; the dates above come from the arXiv API record and
  from the stamps on the two PDFs.
- **Geometry.** Both. For more than two reactors the text specifies a
  "closed one-dimensional chain" with the neighbour index taken modulo the
  number of reactors, which is a ring. That geometry is used only for the
  last results (their Fig. 8: 32 reactors, and a scan over the number of
  reactors). All the core competition results (adaptive success, improvement
  with age, generalisation, teacher and student) use two reactors coupled
  without periodic boundary conditions, an open pair. The schematic first
  figure is from the continuous model in one-dimensional space. The
  companion paper uses one-dimensional space with periodic boundaries.

## What it asks

Whether adaptation to a time-varying environment, meaning a reproductive
advantage in the environment experienced, can arise in a simple
nonequilibrium chemical system that was not designed to learn or to replicate
and has not been through evolution.

## What it shows and how

Source reports:

- **Model.** N products A_i, each made from its own supplied resource R_i by
  its own catalyst C_i. A product can bind and block the catalysts of a few
  other reactions; the blocking is reciprocal and sparse (each reaction has
  three partners, drawn as a random regular graph; N = 50). A binder B_i
  soaks up A_i until it is saturated, which makes the inhibition switch-like.
  Three separated timescales (production slow, inhibition intermediate,
  binding fast) reduce the chemistry to one equation per product: production
  at rate proportional to the influx and to the fraction of free catalyst,
  and dilution. Catalysts and binders are effectively chemostatted. With all
  influxes on, a well-mixed reactor has a number of stable states that grows
  exponentially with N (independent sets of the inhibition graph).
- **Reduction used for the results.** At low noise each product is treated
  as on or off. The authors state that noise-driven switching between
  states, although the system is out of equilibrium, is formally equivalent
  to equilibrium Metropolis dynamics with an energy equal to minus the
  number of active reactions (weighted by influx over dilution) and a
  temperature set by reactor volume, and that this mapping depends on the
  inhibition being reciprocal. The single-reactor model is a hard-core
  lattice-gas (spin-glass) model on a sparse random graph. Space is added as
  reactors coupled by a term that lowers the energy when neighbouring
  reactors have the same reaction active, derived from diffusion at small
  exchange rate. The coupling used (0.5) is, by the authors' own remark, not
  small; they say the continuous model gives qualitatively similar results.
  Simulation is kinetic Metropolis Monte Carlo.
- **Environment.** Each influx is either on or off. An environmental
  sequence switches one influx at a time, 2m switches in a fixed order, each
  reaction appearing an even number of times so that all influxes are on
  again at the end; the sequence is then repeated periodically. Each step
  lasts long enough to relax to the nearest stable state and is short
  compared with full relaxation.
- **Encoding (zero noise, single reactor).** For sequences much longer than
  N the final state is a function of the sequence alone and the initial
  state is forgotten; the number of distinct final states over random
  sequences, counted as a Shannon diversity, grows exponentially with N and
  is close to the total number of states; sequences that differ by a few
  swaps give nearby states (Hamming distance). For shorter sequences
  repeated periodically, the system falls into one of many periodic
  state-cycles, whose number grows exponentially with N at a rate that
  falls as m/N rises.
- **Parameters chosen for the adaptation tests.** m = 40 with N = 50, chosen
  because for long sequences the environment alone fixes the state and the
  outcome of a competition cannot depend on history, which the authors call
  the trivial case. Step duration 10 time units, temperature 0.15, chosen to
  give about one change of state-cycle per ten environmental cycles.
  Training 1000 cycles, test 10 cycles. Averages over 10 random graphs and
  1000 trajectories each.
- **Test of adaptation.** Fixed in advance and stated before the results.
  Train one isolated reactor under sequence 1 and one under sequence 2 from
  the same empty start, for the same number of cycles. Put the two final
  states in two coupled reactors and run sequence 1. Score +1 if the reactor
  that started in the state trained under sequence 2 ends nearer (Hamming
  distance) to the state trained under sequence 1 than to its own starting
  state, -1 for the reverse, 0 for a tie; average over graphs, sequences and
  runs (the signed success score).
- **Results.** (i) Against a state trained on an unrelated sequence the
  signed success is close to 1. (ii) The advantage persists when the two
  sequences share their last steps, and when they differ only by a number of
  swaps in the order of the same steps. (iii) Two states taken from the same
  training run at different ages: the older one wins on average, which the
  authors use to distinguish learning from a response to the last cycle
  only. (iv) Train on one variant of a master sequence and test under
  another variant of the same master, against a state trained on a random
  permutation of the master: the first still wins. (v) All training above
  is in a single well-mixed reactor with no competition, so the adapted
  state arises without selection; competition is needed only to reveal it.
  (vi) A reactor coupled to an already trained neighbour adapts faster, but
  the benefit disappears at long training times because the untaught
  reactor adapts fully by itself. (vii) States trained in larger rings of
  coupled reactors beat states trained in smaller systems or in a single
  reactor.
- **Not designed.** The authors state that nothing is built for learning: no
  objective function, no separation into units and weights, no supervision.
  They also state that taking the inhibition pairs sparse and random is a
  choice they make, and that natural selection is not needed for the
  adaptation.
- **Stated relation to other work.** The nearest physical analogues named
  are disordered materials with hysteretic memory, which lack reproduction;
  designed replicators are said to lack stimulus-specific internal
  diversity. v1, but not v2, also contrasts the model with Kelly-type
  calculations of the fitness value of information, which the authors say
  assume ad hoc multiplication rates and treat information and reproduction
  as separate attributes; and v1 says that the conditions under which a
  replicating physical system can adapt by itself are an open question.

What is supplied by hand (my reading of the model definition): the family of
N chemically specific reactant, product, catalyst and binder species; the
topology of inhibition (sparse, reciprocal, random regular); the timescale
separation; the compartments (reactors are fixed, well-mixed boxes, so the
unit that carries a state is delimited by the modeller); the on-off,
one-at-a-time, strictly periodic drive; the choice of sequence length, noise
and step duration that puts the system in the regime of many state-cycles
with slow hopping; and the two-stage protocol in which the experimenter
extracts a state and seeds it next to another. What arises by itself: which
state-cycle is reached, its specificity to the sequence, and its advantage.

Not in the paper (my reading of the text; figures not inspected):

- No information-theoretic quantity relating state to environment. The only
  entropy computed is the Shannon diversity used to count final states.
  "Encoding" is shown by Hamming distances.
- No entropy production, free energy, work or dissipation. The reduced
  dynamics is an effective equilibrium model.
- No report of whether the winning state has more active reactions over the
  test cycle than the loser, that is, whether winning goes with converting
  more of the supply. The energy function suggests it, and the companion
  paper shows it for constant environments, but this paper does not report
  it. The companion paper says the supplied substrates are never exhausted
  and that selection comes from relative stability and competition for
  space, not from competition for substrate.
- No cost attached to carrying the record. The state is the record.
- Tests use the training sequence itself or close variants of it, repeated
  periodically. Retention of a repeated past and a forecast of a future
  that differs from the past are therefore not separated.
- No statement of limits in v2. The saturation statements are in the
  companion paper and, here, in the remark that an untaught reactor
  eventually adapts perfectly.

## What it leaves open

Thermodynamic cost; how much of the environment's structure is captured per
state variable; behaviour under environments that are random with tunable
correlation instead of periodic; whether the process continues beyond the
finite set of state-cycles (the companion paper says the model is not
open-ended: see `bunin2025-minimal-evolution`).

## What it means for us

Our reading, not the source's:

- It remains the closest prior art to acquisition and function taken
  together, and it is now peer-reviewed. The effect it shows is that, in a
  driven reaction-diffusion system with no designed learner, which
  composition takes over space under a given periodic supply depends on the
  supply history the compositions carry.
- **Its controls are stronger than the L001 note said.** The swap and
  permutation tests compare two states of equal age whose training
  sequences contain the same switching events in a different order. The
  loser has had the same supply, event for event, and differs only in the
  order it records. That is close to removing the record while holding
  supply fixed, and since the record has no cost in this model, cost is
  trivially fixed too. The young-against-old test separates a record built
  over many cycles from a response to the last cycle.
- **What a function claim in our sense would still need** (specific
  measurements or controls this paper does not provide):
  1. Memory and predictive information in bits: the mutual information
     between a reactor's state and the sequence (or the next step of the
     drive), with the split into predictive and non-predictive parts, and a
     curve of competitive advantage against bits in place of a win or loss
     against one alternative.
  2. A test in which the future is not a copy of the past: a stochastic
     drive with tunable one-step predictability, so that retention and
     forecast come apart (K01, K02).
  3. A control matched on the state's own quality: a competitor with the
     same number of active reactions and the same depth in the effective
     energy landscape over the test cycle, but with its correlation to the
     test sequence removed. Without it, "carries a record of this sequence"
     and "happens to be a lower-energy, more stable state under this
     sequence" are the same thing by construction.
  4. Capture: the time-averaged rate at which each competitor converts
     supplied resource during the test, and the dissipation per cycle, in a
     version of the model where both are defined. As it stands the
     advantage is spatial takeover, and the companion paper says it does
     not come from competition for the supply.
  5. Absolute persistence: nothing in the model dies or decays for lack of
     supply, so "persistence" is only relative to a competitor. Our claim
     concerns a subsystem that would cease to exist without capture.
  6. A subsystem that bounds itself. Here the unit is a reactor, or a run of
     reactors, fixed by the modeller.
  7. A cost of holding the record, so that the ablation in K12 (remove the
     predictive content, hold everything else fixed) has something to hold
     fixed.
- It differs from I001 in model (multistable inhibition network in boxes,
  reduced to an effective equilibrium lattice gas; not Gray-Scott spots), in
  observable (competition outcome and Hamming distance) and in having no
  analysis of what the system leaves in its environment.
- The mapping to an equilibrium model with a time-dependent field means the
  "learning" here is the slow descent of a periodically driven glassy system
  into state-cycles that are more stable under that drive. That reading is
  ours; the authors say only that the well-mixed model maps to a spin glass
  and that the closest physical analogues are memory-forming disordered
  materials.
