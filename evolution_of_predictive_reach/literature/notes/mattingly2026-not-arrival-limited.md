---
key: mattingly2026-not-arrival-limited
citation: Mattingly H. H., Kamino K., Ong J., Kottou R., Emonet T., Machta B. B. "E. coli chemosensing accuracy is not limited by stochastic molecule arrivals." Nature Physics 22, 123-130 (2026).
link: https://doi.org/10.1038/s41567-025-03111-4
type: peer-reviewed
read: full text of the main article (PubMed Central, PMC12811142, through the PubMed connector); supplementary sections not read; figures as captions
checked: 2026-12-18
bears_on: [Q6.2, Q1.3, L005]
---

According to PubMed Central, record PMC12811142, [DOI](https://doi.org/10.1038/s41567-025-03111-4).
Authors, volume and pages confirmed in the PubMed record (41550616).

## What it asks

Whether E. coli's information about the chemotactic signal is limited by the
physics of molecules arriving at its receptors, or by its own signalling.

## What it shows and how

Source reports:

- Two information rates are defined for the behaviourally relevant signal
  (rate of change of log concentration): one from the time series of
  molecule arrivals, the physical limit, and one from kinase activity, what
  the cell encodes. Both are derived with Gaussian linear theory and both
  scale as g^2 in shallow gradients.
- Parameters were measured by single-cell FRET and tracking in aspartate
  backgrounds of 0.1, 1 and 10 micromolar.
- The encoded rate is at least two orders of magnitude below the arrival
  limit at every background. Their ratio peaks near 0.014 +/- 0.002 for
  vanishing gradients and rises to about 0.1 at g = 0.4 per mm, because the
  physical limit saturates in steep gradients.
- The cause given is slow internal noise in kinase activity that far exceeds
  filtered arrival noise at observable frequencies.
- Using the 2021 theory, the ratio of drift speeds of a real and an ideal
  cell is predicted to be the square root of the ratio of information
  rates; this is checked in simulation, not by experiment.
- Population spread: the 95th percentile cell is estimated at about five
  times closer to the limit than the median, still far from it.

## What it leaves open

What constrains the internal noise. The speed consequence is predicted and
simulated, not measured. Kinase fluctuations faster than the reporter's
relaxation time could not be measured.

## What it means for us

Our reading: the programme's sentence (later work separated the information
available from arrivals from that encoded in the cell) is accurate. It could
add the size of the gap, which is the finding. For leaf 1.3 the paper shows a
sensor operating far below a physical limit for reasons that are not in the
external physics; it does not price those reasons. Two 2026 preprints by
Endres commenting on this paper are in `leads.md` and were not read here.
