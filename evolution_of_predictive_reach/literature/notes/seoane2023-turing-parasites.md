---
key: seoane2023-turing-parasites
citation: Seoane L. F., Solé R. "How Turing parasites expand the computational landscape of digital life." Phys. Rev. E 108, 044407 (2023). Preprint arXiv:1910.14339.
link: https://doi.org/10.1103/PhysRevE.108.044407
type: peer-reviewed (the version read is the preprint)
read: full text of arXiv v4 (10 November 2023), from the local copy supplied by the programme owner: main text and appendices; figures through captions only; the separate supplementary figures (their reference 46) were not available. The journal reference is taken from the reference guide and was not checked against the publisher's page. Guide key `seoane2023`.
checked: 2026-12-18 (L004; new note)
bears_on: [Q3.2, Q3.3, Q3.1, P04, K20 (archive), AP1 (archive), X03, alert C7]
---

## What it asks

Do parasites that live by predicting their hosts push hosts, and then
themselves, toward greater computational complexity?

## What it shows and how

Source reports, in the bit-guesser model of the 2018 paper (note
`seoane2018-predictability`):

- **Parasites.** A parasite is a guesser whose environment is its host:
  either the host's stored string ("genotype" parasite) or the bits the
  host emits ("phenotype" parasite). The parasite's environment therefore
  has the host's size n. Whatever the parasite earns is subtracted from
  the host.
- **Escape by randomising.** A host of size 10 that flips each emitted bit
  with some probability, against a parasite of size 4: for an intermediate
  range of the parasite's reward share there is a best nonzero flip rate
  that starves the parasite at some cost to the host's own prediction.
  Below that range the parasite dies anyway; above it the parasite
  survives even a fully random host and flipping only hurts.
- **Fixed parasites raise host complexity.** In a 1000-slot ecosystem at
  fixed environment size, adding to every host a size-1 parasite that
  neither dies nor replicates raises the average size of surviving hosts
  after 200 generations, and brings the collapse of the ecosystem to a
  lower cost-to-reward ratio.
- **Co-evolution.** Hosts and parasites both replicate, die, and at
  replication change size by plus or minus one with probability one half.
  With parameters at which hosts alone settle at size 1, both populations
  climb in size, with long plateaus, occasional collapses to complex hosts
  with simple parasites, and recoveries. The gap between host and parasite
  size grows roughly linearly. Runs were stopped when host size reached
  the environment size (50); the authors report no sign of slowing and
  suggest the process is open-ended. One hundred repeats per parameter
  setting are reported in the supplement.

## What it leaves open

The authors: how the complexity is implemented; whether host and parasite
sizes must keep some relation for the race to continue. Not in the paper
(my observation): mutual information during the co-evolution runs (it is
shown only as a static function of size); the total reward drawn from the
external environment over time; hosts that can randomise during the
co-evolution runs (the flip rate is studied only in the static experiment,
as far as the text shows); any limit on supply, since every evaluation
draws a fresh environment and nothing is depleted.

## What it means for us

Our reading:

- **What is prescribed and what arises.** Prescribed: one-parameter
  families of hosts and parasites, the optimal string at each size, costs
  and rewards per bit, the rule that a parasite's environment is its host
  and its income is the host's loss, mutation in steps of one, an external
  environment that is renewed at every evaluation. Arises: the direction
  and persistence of the climb, the plateaus and collapses. Agents,
  heredity and selection are assumed.
- **This is the nearest thing found to exploitation generating further
  opportunities without a listed sequence.** No list of environments is
  written down for the parasites: each increase in host size is a new,
  larger environment for them, produced by the hosts' response to being
  exploited. The opportunity is another predictor, not a physical supply.
- **It qualifies a statement in `knowledge/Q3.3.md`**, that no model shows
  the quantity rising without a preset bound. Here memory size rises until
  it meets the model's limit (a guesser cannot be larger than its
  environment), with no saturation observed before that. What rises is
  memory size, not a measured predictive information, and the claim of
  open-endedness is the authors' extrapolation.
- **Relation to our arms-race results (P04; K20, archive, proposed).**
  Same mechanism: capacity rises because being predictable is costly. Two
  differences matter. Larger hosts also guess more of the external
  environment, so gross intake from outside per attempted bit can rise
  with the race (bounded by one reward per bit); the paper does not report
  it. And supply is unlimited. The archive's finding that capacity rises
  while community capture falls was obtained at fixed supply and should
  not be assumed to carry over or to be contradicted.
- **The guide's check** (a host free to randomise may escape) is borne out
  for one static pairing and not tested in the dynamics. Legacy dead end
  X03 (a randomly behaving host dominates defensive memory) is the same
  point.
- Nothing here is physics alone, and nothing is predicted about the future
  of a physical supply.
