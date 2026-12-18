---
key: tagkopoulos2008-predictive-networks
citation: Tagkopoulos I., Liu Y.-C., Tavazoie S. "Predictive behavior within microbial genetic networks." Science 320 (5881), 1313-1317 (2008).
link: https://doi.org/10.1126/science.1154456
type: peer-reviewed
read: a tool's account of the PubMed Central author manuscript (PMC2931280), from one query; the text itself was not retrieved (PubMed Central does not release it through the connector). The supplement, which holds the simulation details and competition data, is not on that page. Citation details confirmed in PubMed (PMID 18467556). Everything below is the tool's report of the paper and should be checked before reuse.
checked: 2026-12-18 (L004; new note)
bears_on: [Q2.1, Q2.2, Q3.1, Q3.2]
---

## What it asks

Can biochemical networks evolve to anticipate environmental changes from
correlated signals, and do real microbes show such anticipation?

## What it shows and how

Source reports (through the tool's account):

- **Simulation.** Populations of networks of genes, transcripts and
  proteins evolve by random changes to rates and wiring. Signals in the
  environment precede the appearance of a resource by a delay, according
  to a logical rule (delayed gates including exclusive-or, and other
  temporal tasks; nine environments in all). Expressing the pathway that
  harvests the resource is costly; energy is what is harvested minus the
  cost of expression. High-fitness networks arose in all nine
  environments, with varying frequency. In the exclusive-or case, which
  the authors call especially hard, the winning lineage was unstable for
  over a thousand epochs and its final form followed a gene duplication.
- **E. coli.** Transcriptional responses to a rise in temperature and to a
  fall in oxygen are correlated, as would suit passage into a mammalian
  gut where the first precedes the second. After growth for fewer than a
  hundred generations in a regime with the opposite pairing, the
  correlation was much reduced and growth in the new regime rose by more
  than half.

## What it leaves open

On the page as reported: no test in which a network that has learned one
regularity is then exposed to a second, and no comparison of success rates
across tasks of different difficulty. Whether the supplement has either
could not be checked.

## What it means for us

Our reading, with the caution above:

- **Does learning one regularity change the value of learning a second?**
  Not addressed, as far as could be established. The one relevant hint is
  the role of a gene duplication in reaching the hardest task, which is
  about how capacity becomes available, not about value.
- What is prescribed: the signals, the rule linking them to the resource,
  the costly response pathway, the energy and fitness rules. What arises:
  the network that anticipates. Heredity and selection are assumed.
- The decoupling experiment shows that an anticipatory coupling is lost
  quickly when the environment stops rewarding it, the same point the
  guide makes for Mitchell et al. 2009.
