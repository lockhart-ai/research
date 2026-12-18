---
key: lindgren2015-coarse-graining
citation: Lindgren K. "An information-theoretic perspective on coarse-graining, including the transition from micro to macro." Entropy 17, 3332-3351 (2015).
link: https://doi.org/10.3390/e17053332
type: peer-reviewed (largely a review of the author's framework)
read: full text through a fetch tool's account of the publisher PDF hosted by Chalmers
checked: 2026-12-17
bears_on: [I001, Q0.1, Q1.3, thermodynamically consistent reaction-diffusion]
---

## What it asks

How is the information in a spatial chemical pattern distributed over
position and length scale, and how does its flow relate to entropy
production?

## What it shows and how

Source reports: for a reaction-diffusion system exchanging matter with a
reservoir, the total information relative to equilibrium concentrations
splits into a chemical part (mean concentrations out of equilibrium) and a
spatial part (the pattern). A density of information over position and
length scale is defined by Gaussian smoothing, with a continuity equation
linking a flow across length scales, a flow in space and a source at the
boundary. The flow leaving at the finest scale is identified with entropy
production. A sustained pattern requires an inflow of chemical information
from the reservoir, which the paper equates with free energy. The Gray-Scott
self-replicating spot pattern appears as an illustration of the
decomposition, without a quantitative analysis. The environment is constant.
Nothing is said about information about the environment or about prediction.

## What it leaves open

Quantitative application to spot dynamics; a microscopically reversible
treatment of the reactions (only sketched); any time-dependent reservoir.
The earlier paper where the Gray-Scott analysis is said to be carried out
(Lindgren, Eriksson and Eriksson, 2004) was located and not read; see
`leads.md`.

## What it means for us

Our reading: this is prior art on "measuring information in Gray-Scott
spots", and it is a different quantity from I001's. It is information in
the pattern relative to equilibrium (a free-energy-like measure of
structure), with a steady supply. I001 measures information the pattern
holds about a varying supply. The two should not be confused in the I001
report, and the scale-resolved density may be a useful companion measure in
`lib/`. The identification of fine-scale information outflow with entropy
production also offers a route to the consistency the working model lacks.

## Addendum, L002 (2026-12-17)

The 2004 paper could not be reached in L002 either: the publisher link
could not be followed by our fetch tool, the Chalmers record holds no file,
and a title search found no other copy. A second pass over this 2015 paper
(again through a fetch tool's account of the publisher's page, which was
cut off within the reference list) confirms that it defers to the 2004
paper for the details of the Gray-Scott analysis, gives no reactions, rates
or numbers for that example itself, and treats it as an illustration. What
the 2004 paper shows quantitatively is therefore still unknown to us. The
expression this paper gives for entropy production density (a diffusion
term, squared gradient over concentration, plus a reaction term weighted
by the logarithm of concentration over its equilibrium value) has the same
form as in `mahara2004-reversible-gray-scott` and
`falasco2018-turing-information`.

