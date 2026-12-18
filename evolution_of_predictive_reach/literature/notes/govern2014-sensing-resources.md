---
key: govern2014-sensing-resources
citation: Govern C. C., ten Wolde P. R. "Optimal resource allocation in cellular sensing systems." Proc. Natl. Acad. Sci. USA 111 (49), 17486-17491 (2014). Preprint arXiv:1308.1449, titled "How biochemical resources determine fundamental limits in cellular sensing" (v2 30 Jan 2014); that the preprint is the same work is inferred from authors, abstract and content, not stated in the arXiv record.
link: https://doi.org/10.1073/pnas.1411524111
type: peer-reviewed
read: the PNAS abstract (PubMed), and of the arXiv v2 PDF text - the abstract, the opening, the section on sampling at the molecular level with its equation for the fraction of independent samples, the caption on the cost of over-sampling, and the closing discussion with the allocation rule. The rest of the preprint and all of the PNAS text were not read (PubMed Central returned no full text).
checked: 2026-12-17 (L002; new note). The programme owner's lead named no authors; this is the work it most plausibly refers to, and the underlying point goes back to Berg and Purcell 1977, which the paper cites and which was not opened.
bears_on: [Q1.3, D004, cost, K04]
---

## What it asks

Which cellular resources limit the precision of sensing a concentration,
and which can be traded for one another?

## What it shows and how

Source reports:

- A receptor's state stays correlated with itself over a correlation time
  set by ligand binding and unbinding. Reading the same receptor again
  sooner than about twice that time gives a sample that is not independent
  of the last. The fraction of samples that count as independent is one
  over (one plus twice the correlation time divided by the interval between
  samples).
- A network at equilibrium can get at most one independent measurement per
  receptor, however long it appears to integrate. Taking several over time
  needs a driven network that stores each reading in a chemically modified
  readout molecule.
- Each stored sample needs time (to be independent), a readout molecule
  (to hold it) and fuel (to hold it reliably; they give about 4 kT as the
  least for reliable storage, and note that ATP hydrolysis supplies about
  20 kT). The three classes of resource do not compensate for one another;
  the scarcest sets the precision.
- Sampling more often than once per correlation time raises fuel and
  protein cost with little gain in independent samples. The stated optimum:
  sample about once per correlation time, with the number of independent
  measurements, the number of readout molecules and the work in kT all
  about equal. The PNAS abstract states that the chemotaxis network of
  *E. coli* obeys this rule; the preprint derives from it a testable ratio
  of time scales for that network.

## What it leaves open

Time-varying signals (treated in later work by the same group, not read);
prediction; records outside the cell.

## What it means for us

Our reading: this is the cost side of "re-read the environment or
remember". A source that renews slowly yields few independent readings per
unit time, and each extra reading costs fuel and a storage molecule whether
or not it is independent. So re-reading a slow record faster than it
renews is pure cost, and the stored readout molecule is the internal
memory. Together with `lee2024-constructing-stability`: a more persistent
environment calls for fewer readings held for longer.
