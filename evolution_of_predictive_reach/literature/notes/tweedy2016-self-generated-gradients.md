---
key: tweedy2016-self-generated-gradients
citation: Tweedy L., Knecht D. A., Mackay G. M., Insall R. H. "Self-generated chemoattractant gradients: attractant depletion extends the range and robustness of chemotaxis." PLoS Biol. 14 (3), e1002404 (2016).
link: https://doi.org/10.1371/journal.pbio.1002404
type: peer-reviewed
read: full main text and figure captions, from PubMed Central (PMC4794234), retrieved through the PubMed connector. Methods and supplementary text were not read. Citation details confirmed in PubMed (PMID 26981861). A 2016 review by the same group in Curr. Opin. Cell Biol. is a different work and was not read.
checked: 2026-12-18 (L004; new note)
bears_on: [Q3.2, Q1.2, D004, N001, P08, alert C9]
---

## What it asks

What happens when the cells that follow a chemical gradient are also the
ones that make it, by breaking the attractant down?

## What it shows and how

Source reports:

- **Experiment.** Dictyostelium cells placed in a well under agarose that
  contains folate at a uniform concentration. There is no gradient at the
  start. The cells degrade folate around them and then move outward,
  directed, for about 7 hours and 5 mm, longer and farther than in
  standard assays with an imposed gradient. Without folate there is no
  directed movement.
- **Model.** Identical simulated cells doing a persistent random walk
  biased by the local difference in receptor occupancy across the cell,
  each removing attractant locally with saturating kinetics. With a
  realistic receptor affinity the model reproduces the distance travelled
  over a hundredfold range of concentrations.
- **A guided front and an unguided rear.** A dense wave of cells forms at
  the front. Only those cells experience a gradient; behind them the
  attractant is essentially gone and cells move without direction. The
  wave holds just enough cells to consume what diffuses to it, so its
  behaviour does not depend on how many cells started, and the fraction of
  the population that is guided falls over time (in one simulation from
  all cells to about a quarter in six hours). Cells that lead early tend
  to keep the lead. Tracking of over 500 real cells shows the same split.
- **Direct measurement.** Mass spectrometry of agarose slices after 10
  hours: from 40 micromolar initially, folate above the wave is below 1
  micromolar and negligible behind it.
- **Alternatives.** Contact inhibition alone gives spreading without a
  front wave. A secreted repellent gives long-range spreading without a
  sharp front. A freely diffusing degrading enzyme still gives the wave.
- **Imposed gradients.** In a standard chamber assay with a high source
  concentration, simulated cells that cannot degrade the attractant are
  saturated and do not migrate, as real cells do with a non-degradable
  analogue. With degradation the gradient the cells see is far from the
  imposed linear one and orders of magnitude lower.
- **Range.** From a threshold of 1% difference in receptor occupancy, the
  authors calculate that a diffusing point source guides cells well only
  below about 1 mm, while a self-generated gradient travels with the cells
  and has no such limit.

## What it leaves open

No information measure, no energetics, no fitness. The benefit is stated as
range and robustness of guidance.

## What it means for us

Our reading:

- **Does a consumer's own depletion create information that it then uses?**
  Yes, in a plain sense. Before consumption the attractant field says
  nothing about direction. Consumption by a localised group makes a steep
  local gradient that points away from where the group has been. The same
  cells read it at once.
- **What is prescribed and what arises.** Prescribed: the ability to sense
  a difference in occupancy and to bias movement by it; the degradation.
  Arises: the gradient, the travelling wave, the division into guided and
  unguided cells among identical individuals. Agents are assumed; heredity
  and selection play no part.
- **The record left behind is empty.** Behind the front there is no
  attractant and so no cue. For D004 and N001, which treat the depletion
  left by consumers as a record a later system might read, this is a case
  where the usable information sits only at the moving edge of the
  depleted region and the interior is uninformative except by absence.
- **Privacy of the return.** The cue is available only to those at the
  front, and position at the front persists. That is a physical route to a
  partly private return from a public record, which Q3.3 lists as not
  shown.
- The advantage measured is reach in space, not captured free energy.
