---
id: L004
date: 2026-12-18
type: specific question
status: reported
branch: lit/L004-self-reinforcement-reads
---

# Report on L004: reads bearing on self-reinforcement and function

Conventions. A statement attached to a citation is what that source
reports. Paragraphs or bullets headed **Our reading** are ours. The table
"What was read" says how much of each work was read and in which version;
where a work was reached only through a tool's summary, every statement
taken from it carries that caution. Preprints are labelled. Citation
details for the six biomedical papers were confirmed in PubMed, and four
of them were read from PubMed Central.

## Summary

1. Exploitation does generate further opportunities in three known ways,
   none of which is a sequence that demands finer forecasts of a physical
   supply: by-products open resource niches without any information;
   depletion makes a gradient that the depleters follow at once; and one
   predictor's growth is a new target for another predictor. Alert C7
   stands.
2. Linear, threshold-shaped and concave returns are statements about three
   different objects (a bound over all strategies, a frontier for one
   task, a curve along one family of designs) and are consistent. Two new
   qualifications: optimal strategies can jump and regress, and one source
   reports a non-convex frontier that I could not verify.
3. At one temperature there is no second source of fluctuations and no net
   gain. Under chemical driving the two reservoirs are a fuel and a load,
   and the known bound says the driven side receives at most what the
   driving side draws, through an energy channel and an information
   channel. The bound is in the literature; no result covers a spatial,
   self-organised subsystem or information about a supply's future.
4. In Lee, Flack and Krakauer the only cost of memory that enters the
   feedback falls with memory duration and so reinforces it. A cost that
   rises with memory is discussed but not put in the model.

New alert entries: A8 to A10, C15 to C19.

## What was read

| Work | Type | What was read |
| --- | --- | --- |
| [Seoane and Solé 2018](https://doi.org/10.1098/rsos.172221) | peer-reviewed | Full published text, local copy |
| [Seoane and Solé 2023](https://doi.org/10.1103/PhysRevE.108.044407) | peer-reviewed; preprint read | Full text of arXiv v4 with appendices, local copy; supplementary figures not available |
| [Goldford et al. 2018](https://doi.org/10.1126/science.aat1168) | peer-reviewed | Full main text (PubMed Central author manuscript); supplement not read |
| [Marsland et al. 2019](https://doi.org/10.1371/journal.pcbi.1006793) | peer-reviewed | Full main text (PubMed Central); supplementary text not read |
| [Tweedy et al. 2016](https://doi.org/10.1371/journal.pbio.1002404) | peer-reviewed | Full main text (PubMed Central); methods and supplement not read |
| [Cremer et al. 2019](https://doi.org/10.1038/s41586-019-1733-y) | peer-reviewed | Full main text (PubMed Central author manuscript); captions in part; supplementary text not read |
| [Tagkopoulos et al. 2008](https://doi.org/10.1126/science.1154456) | peer-reviewed | A tool's account of the author manuscript, one query; text not retrieved |
| [Mitchell et al. 2009](https://doi.org/10.1038/nature08112) | peer-reviewed | Abstract only, through a tool's account |
| [Moffett and Eckford 2022](https://doi.org/10.1103/PhysRevE.105.014403) | peer-reviewed; preprint consulted | A tool's account of the arXiv v1 page, two queries; text not retrieved |
| [Tottori and Kobayashi 2025](https://doi.org/10.1103/nz4j-tyv1) | peer-reviewed; preprint read | arXiv v1: estimation part in full, control extension in part; companion paper not read |
| Sowinski et al. 2023; Brand et al. 2024 | peer-reviewed; preprint | Not re-fetched. L002's notes, which rest on full reads of the arXiv versions, were re-read |
| [Leighton, Ehrich and Sivak 2024](https://doi.org/10.1103/PhysRevX.14.041038) | peer-reviewed; preprint read | arXiv v2 in full except Appendix B |
| [Ehrich and Sivak 2023](https://doi.org/10.3389/fphy.2023.1108357) | peer-reviewed review; preprint read | arXiv v2: with L003's sections, now everything except the appendices |
| [Penocchio, Avanzini and Esposito 2022](https://doi.org/10.1063/5.0094849) | peer-reviewed; preprint read | arXiv v2: theory and the self-assembly example in full; the light-driven motor and conclusions in part; appendices not read |
| Lathouwers and Sivak 2022 (arXiv:2111.08781; Phys. Rev. E 105, 024136 as cited by Ehrich and Sivak) | peer-reviewed; preprint read | arXiv v2 through the derivation of the bound; later sections in part |
| [Lee, Flack and Krakauer 2024](https://doi.org/10.1098/rspb.2024.1606) | peer-reviewed; preprint read for this question | Preprint v2 (arXiv:2209.00476): Results 3 and 4 and SI Appendix C in full. Published supplement not reached |

Fetching. Hosts refused by the network proxy: the arXiv mirror that serves
HTML renderings, and the `www` address of arXiv. Where a search had also
returned an address on the main arXiv host, that was used; otherwise the
work is recorded as not reached in full in `leads.md`.

## 1. Can exploitation generate further opportunities without a prescribed sequence?

### What each work shows

**Bit-guessers.** In [Seoane and Solé 2018](https://doi.org/10.1098/rsos.172221)
agents of memory size n guess bits of random tapes of length m, paying per
attempt and earning per hit; the best string for each agent on each tape
is given. Longer tapes are less predictable and longer memories predict
more of them, so for a cost-to-reward ratio above one half there are tapes
on which only larger agents break even. A rule that promotes a successful
agent to a longer tape and demotes an unsuccessful one makes each size
settle at its own break-even length. When guessed bits are temporarily
exhausted, small agents survive only between a lower and an upper tape
length. The authors ask, without answering, whether co-evolution of agents
and environments could be open-ended.

[Seoane and Solé 2023](https://doi.org/10.1103/PhysRevE.108.044407)
(preprint read) add parasites that earn by predicting a host's stored
string or its output, at the host's expense. With memory size mutating in
single steps, hosts and parasites both climb from settings at which hosts
alone stay at size one, with plateaus and collapses, until the run is
stopped at the model's limit. The authors report no slowing and suggest
open-endedness. In a separate static experiment a host can instead
randomise its output, which defeats the parasite only for an intermediate
range of the parasite's reward.

**Cross-feeding.** [Goldford et al. 2018](https://doi.org/10.1126/science.aat1168)
grew natural microbial communities on one carbon source; many species
persisted, isolates grew on one another's spent medium, and communities
kept growing after the supplied sugar was gone, making about a quarter as
much biomass on secretions. A consumer-resource model with a random
by-product matrix, subject to energy conservation, gives coexistence;
without the matrix one species wins. [Marsland et al.
2019](https://doi.org/10.1371/journal.pcbi.1006793) write the model in
energy fluxes with a fixed leaked fraction and find two regimes: at low
supply or leakage, a one-directional, ordered succession of secreted
resources with few species; at high supply and leakage, a web with loops
and no order.

**Self-generated gradients.** In [Tweedy et al.
2016](https://doi.org/10.1371/journal.pbio.1002404) cells in a uniform
attractant degrade it and then follow the gradient they have made, for
about 5 mm and 7 hours. Only a front wave of cells is guided; behind it
the attractant is gone, as mass spectrometry confirms. In [Cremer et al.
2019](https://doi.org/10.1038/s41586-019-1733-y) bacteria on a rich medium
with a low-dose attractant expand at about 3.2 mm per hour, against 0.62
without the attractant, where expansion matches a wave of growth and
random motion. Total population grows faster with the attractant, a
mutant unable to sense it gains nothing, and the gain needs the attractant
to be dilute. Neither paper measures information or energy.

**Microbial anticipation.** [Tagkopoulos et al.
2008](https://doi.org/10.1126/science.1154456) (through a tool's account)
evolve simulated regulatory networks to anticipate a resource from
earlier signals, and show that a correlated response to temperature and
oxygen in E. coli weakens within a hundred generations when the
correlation is reversed. [Mitchell et al.
2009](https://doi.org/10.1038/nature08112) (abstract only) report that an
early stimulus prepares microbes for a later one and that the response is
lost when the pairing is removed.

### What is prescribed and what arises

| Model | Prescribed by hand | Arises from the dynamics | Agents, heredity, selection | Information needed |
| --- | --- | --- | --- | --- |
| Bit-guessers 2018 | Families of tapes and of agents; the best string for each pair; cost and reward per bit; the promotion rule; depletion as a factor on reward | Which size breaks even where; sorting of sizes by environment | All three assumed; no mutation of size | Income is the prediction score |
| Turing parasites 2023 | The same, plus: a parasite's environment is its host; its income is the host's loss; mutation of size by one; a fresh tape at every evaluation | The climb, its plateaus and collapses | All three assumed | Income is the prediction score, of the tape for hosts and of hosts for parasites |
| Cross-feeding models | The list of resource types; the by-product matrix; the leaked fraction; the species pool | Which by-products accumulate; who coexists; the flux network and whether it has an order | Fixed heritable types, competition; no mutation, no sensing | None |
| Self-generated gradients | Sensing and biased movement; degradation or consumption; in Cremer et al. a cue separate from the fuel | The gradient; the travelling front; guided and unguided cells among identical ones | Agents assumed; selection not part of the result | Sensing of a local difference; not measured |
| Tagkopoulos et al. (tool's account) | Signals, the rule linking them to the resource, a costly response pathway | The anticipating network | All three assumed | Anticipation is what is selected |

### Does learning one regularity change the value of learning a second?

Not answered by what was reached. The tool's account of Tagkopoulos et al.
found no experiment of that kind in the main text, and Mitchell et al. was
available as an abstract only.

### Our reading

- **Three mechanisms exist, and each stops short of the programme's
  question.** (i) By-products: consuming a supply releases further
  resources, in an order that is an outcome. No information is involved,
  the set of resource types is fixed, and each step passes on only part of
  the energy, so later niches are smaller and nothing reaches supply the
  environment did not provide. (ii) Self-made cues: depletion turns a
  uniform field into a gradient. The writers read it at once, the usable
  part is at the moving edge, the interior is left with no cue, and the
  return is earlier access to supply that was already there. (iii)
  Predictors as targets: where income comes from predicting another
  predictor, each gain in one side's memory is a new opportunity for the
  other, and the published model shows no saturation short of its limit.
- **No work read generates, from supply, transport and depletion alone, a
  sequence of opportunities that each demand a finer forecast.** The
  statement the programme starts from holds. It can be sharpened: a
  sequence of opportunities without forecasts is known (cross-feeding),
  and a sequence demanding ever more prediction is known only where the
  thing predicted is another predictor, with agents, heredity and
  unlimited supply assumed.
- **Depletion as a driver.** In the 2018 bit-guesser model depletion closes
  the simplest environments and a prescribed rule moves agents to harder
  ones. This matches what the archive calls loss avoidance (AP1, archive,
  proposed).
- **For D004 and N001.** The self-generated gradient is the measured case
  of a record written by exploitation, and it does not behave as a store
  for later readers. It also shows one physical way a return from a public
  record can be partly private: only those at the front can read it.
- **A reading that differs from the archive's.** `knowledge/Q1.2.md`
  records a review finding (AX6, archive, proposed) that Cremer et al. has
  no zero-information baseline. The paper's receptor mutant, in the same
  medium, is a baseline with the response to the cue removed, for
  expansion and for population size though not for work.

## 2. What shape is the return against bits?

### The three shapes and where each arises

| Shape | Source | Object | Assumptions |
| --- | --- | --- | --- |
| Linear | KL05 (Piñero et al. 2026, through a tool's account); the bound that [Moffett and Eckford 2022](https://doi.org/10.1103/PhysRevE.105.014403) set out to complement, as the tool's account describes it | An upper bound on gain in growth rate, over all strategies, proportional to the mutual information between cue and environment, up to the environment's entropy | Multiplicative growth; bets can be divided freely; the information budget is the only limit |
| Concave | Leaf 3.1; alert C13 (Still 2020); Moffett and Eckford where their rate-distortion function is convex | The best return achievable on one fixed task with at most a given information | Strategies can be mixed freely; return is averaged; the task has a ceiling |
| Threshold | Alert C3: Sowinski et al. 2023 (L002's note) | Viability along one family of interventions that degrade one channel | A sensor with bounded noise and an action with a tolerance; no optimisation over strategies |
| Near-linear, then S-shaped | Brand et al. 2024, preprint (L002's note) | The same kind of curve for a different channel | Scarce resources give the near-linear case |
| Jump in strategy | [Tottori and Kobayashi 2025](https://doi.org/10.1103/nz4j-tyv1), preprint read | The optimal design as resources vary; the optimal value is continuous with a kink | Linear dynamics, quadratic costs, a cost on controlling memory |

Moffett and Eckford (through a tool's account): the least information
needed for a given loss of growth rate is a rate-distortion function,
solved in closed form for two binary cases and numerically otherwise, for
environments independent in time. The account says the authors assume
strict convexity to prove a unique optimum under a convex cost, and that
they report non-convex functions for one model.

Tottori and Kobayashi: as sensing becomes noisier, or memory cheaper or
more reliable, a memory-using strategy appears as a separate stationary
point before it becomes the best; memory is used only for intermediate
sensor noise.

### Our reading

- **The three shapes are consistent because they describe nested
  objects.** The linear law is an outer bound that holds for every
  strategy. The concave curve is the exact frontier for one task; it lies
  under the bound, touches it where free division of bets is possible and
  flattens at the task's ceiling. A threshold curve is one path under the
  frontier, along which only one channel's fidelity changes. A path can be
  convex in places; the frontier cannot be, when mixing is free.
- **What would make them inconsistent** is a frontier that is not concave.
  The non-convex rate-distortion functions reported in Moffett and Eckford
  would be such a case if they survive a direct read. I could not check
  them, and the standard theory gives convexity from mixing, so this is
  recorded as open (alert C18) and not as a finding.
- **Still unchecked.** Nobody has computed the concave envelope of the
  Sowinski curve; L002's remark stands.
- **Shape of the frontier is not shape of the path to it.** Tottori and
  Kobayashi show an optimum that moves discontinuously and a local optimum
  that persists after it has been overtaken. For leaf 3.1 this matters
  more than the shape itself: a concave frontier does not give a system a
  route along it.
- None of these curves is for predictive information about a time-varying
  supply, and none has a physical cost on the same axis.

## 3. What replaces a temperature difference under chemical driving?

### What the sources report

[Leighton, Ehrich and Sivak 2024](https://doi.org/10.1103/PhysRevX.14.041038)
(preprint read in full). For two subsystems with bipartite dynamics, each
with its own heat bath, total output power at steady state is at most
k (T_X - T_Y) times the information flow due to the colder one (Eq. 18),
and the same per cycle under periodic driving (Eq. 30). The bound is
looser than Carnot's. Work includes chemical work: in the double
quantum-dot example one dot sits between two leads at different chemical
potentials and a second dot, with one lead, measures it; electrons are
pumped uphill only when the second dot is colder, and at equal
temperatures there is no positive output.

[Ehrich and Sivak 2023](https://doi.org/10.3389/fphy.2023.1108357)
(preprint). The review's setting is isothermal systems driven by chemical
reactions and loads. For a two-component machine at steady state (Eq. 46):
input power into the upstream component, at least the transduced power
plus kT times the information flow, at least the output power from the
downstream component. A machine can work by transducing energy, by
generating correlations that the downstream part uses to rectify its own
fluctuations, or by both. With feedback the direction of information flow
is not fixed in general (already alert C12).

Lathouwers and Sivak 2022 (preprint). Two coupled rotary subsystems at one
temperature, each driven by its own chemical reservoir with opposing
forces: the same bound, computed. Information flow is zero without energy
barriers and peaks at intermediate coupling with them.

[Penocchio, Avanzini and Esposito 2022](https://doi.org/10.1063/5.0094849)
(preprint). For deterministic, nonlinear, well-mixed networks with
chemostats, a mutual information between two labelled features of the
same species is defined from concentrations, and each of two subnetworks
obeys a second law with an information flow. In a fuelled self-assembly
model the chemostats' work, the fuel current times the difference in
chemical potential between fuel and waste, enters only the fuelling
subnetwork; the assembly subnetwork is kept from equilibrium by an energy
flow and an information flow, which together divided by the fuelling work
define an efficiency between zero and one. With no energetic bias the
information flow is the only channel. At weak driving in another parameter
set it is negative.

### Exactly what the two sources are

**Our reading.**

- **With two thermal baths** the two sources are the baths. The
  information is built by the dynamics of the subsystem in the colder bath
  and used by the one in the hotter bath, and net work comes out.
- **At one temperature with chemical driving there are not two sources of
  fluctuation, and there is no net output.** Equation 18 with equal
  temperatures gives total output at most zero, with chemical work
  included in the total. What takes the place of the pair of baths is a
  pair of chemical work reservoirs:
  1. the **fuel**: a reaction whose reactant and product are held at
     different chemical potentials by chemostats, coupled to the upstream
     subsystem, which plays the controller;
  2. the **load**: either a second reaction held away from equilibrium in
     the opposite sense, which the downstream subsystem drives uphill, or
     the downstream subsystem's own state, held away from its equilibrium.
  The bound is the chain in Eq. 46 of Ehrich and Sivak. The role played by
  the factor (T_X - T_Y) is played by nothing: the information flow is
  priced at kT on both sides, so information is a channel for passing free
  energy along and never a source of it.
- **KL01 reworded for our case:** a subsystem at one temperature can
  receive, through information about another subsystem, at most the
  chemical work that the other draws from its fuel, less what that other
  dissipates. Naming the "two sources" in the working model means naming
  the fuel reaction and what is driven.
- **Does any result cover our case?** In part. Covered: isothermal,
  chemostatted, deterministic, nonlinear, at steady state (Penocchio et
  al.); two parts each with its own chemical drive (Lathouwers and Sivak;
  Ehrich and Sivak). Not covered by anything read: space; a subsystem that
  is a self-organised pattern, not a component with labelled states;
  information about the future of a time-varying supply, as opposed to
  information one part holds about another at the same time; and more than
  two parts, for which the review says transduced work between a pair is
  not defined in general.
- **For the working model.** Gray-Scott has one driving process and no
  labelled double states. If "capture" is to mean anything there, the
  second of the two loads above is the only one available: free energy
  held in the spot. Penocchio et al. give a definition of it for networks
  with the right structure (alert C16), and alert C8 already requires
  reversible reactions and a chemostatted supply before it can be
  computed.

## 4. Does a cost of memory change the feedback found by Lee, Flack and Krakauer?

Source reports (preprint v2; the published supplement was not reached).
Two costs of memory appear. A metabolic cost of longer memory is estimated
from scaling laws and kept outside the competition between types. Inside
the competition the cost of memory is a complexity term equal to
log2(1 + 1/tau_m), which is largest for short memory and vanishes for long
memory. Appendix C states that adding it only moves the optimal memory to
a larger value, and that under perturbative assumptions a passive
population is driven toward stronger stabilisation and lower sensory
precision. Stabilisers also pay a cost proportional to how far they move
the switching rate.

**Our reading.**

- The cost of memory that is in the model strengthens the feedback: it
  penalises short memory.
- Whether a cost that rises with memory duration would halt or reverse the
  ratchet is not tested. The authors' own two scalings, a benefit that
  falls toward zero as the environment slows and a metabolic cost that
  rises, would give a finite end point if combined. That is an inference,
  not their result.
- The condition for the ratchet, that the stabiliser alone enjoys the
  slower environment, is unchanged by the costs.
- KL03 and alert A6 should say "no cost that rises with memory duration".
- The preprint's text and one figure caption disagree about which way the
  complexity weight tips the contest between stabilisers and
  destabilisers; see the note.

## What bears on plans

| Plan or statement | Entry | Effect |
| --- | --- | --- |
| `knowledge/Q1.2.md` section 6: derive what replaces the temperature difference for an isothermal pair with two chemostats | A8, C15 | Pre-empted. The bound exists; the open part is space, patterns and prediction of a supply |
| KL01: "net gain needs two sources of fluctuation" | C15 | Needs rewording for one temperature: no net gain; a fuel and a load |
| Function step: "capture of free energy" in the working model | C15, C16; C8 | Must be stated as transduction to a load or as free energy held in the structure; a definition exists for networks with labelled double states |
| `knowledge/Q3.3.md`: no model shows the quantity rising without preset bound | A9 | Qualify for heredity-assumed models; physics-alone statement stands |
| D004, N001: depletion as a record a later system reads | A10 | The measured cases show immediate use by the writers and an empty interior |
| `knowledge/Q3.1.md`: cross-feeding leads from memory | C17 | Citations verified; a no-information baseline |
| Leaf 3.1's concavity premise; K09's smooth law | C18 | Optima can jump and regress; one unverified report of a non-convex frontier |
| KL03's conditions | C19 | "No cost of memory" should be narrowed |

## Not reached, and limits of this report

- Mitchell et al. 2009 in full; the text of Tagkopoulos et al. 2008 and of
  Moffett and Eckford 2022 (both through a tool's account only); the
  published supplement of Lee et al. 2024; the supplementary figures of
  Seoane and Solé 2023; the supplements of Goldford et al. and Marsland et
  al. Details in `leads.md`.
- Sowinski et al. and Brand et al. were not re-fetched; question 2 relies
  on L002's notes for them.
- Every physics paper was read as an arXiv version; no journal text was
  compared.
- `bibliography.md` and `map.md` were not updated with the new notes.
- No citation index was used. The search for chemically driven information
  engines followed one reference list and is not a survey.
