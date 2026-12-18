---
key: saha2023-nonequilibrium-bath
citation: Saha T. K., Ehrich J., Gavrilov M., Still S., Sivak D. A., Bechhoefer J. "Information engine in a nonequilibrium bath." Physical Review Letters 131, 057101 (2023).
link: https://doi.org/10.1103/PhysRevLett.131.057101
type: peer-reviewed (experiment)
read: full main text of the arXiv version, arXiv:2208.00288v1 (30 July 2022). The appendix was not read. Crossref lists a correction attached to the journal article; it was not opened, so the numbers below are those of the preprint.
checked: 2026-12-17
bears_on: [Q1.2, Q1.4, K05, K06, P05]
---

## What it asks

Can an information engine extract more than the thermal limit, and more
than its own running cost, if the bath it rectifies is out of equilibrium?

## What it shows and how

What the paper reports.

**Setup.** A micron-scale bead in water, held in an optical trap against
gravity. The bead's position is measured every 20 microseconds and the
trap is ratcheted upward when the bead has fluctuated above the trap
centre, storing gravitational energy with no net trap work. A fluctuating
electric field, made from the amplified thermal voltage noise of a
resistor, adds nonequilibrium forcing. The measuring and control
apparatus stays at room temperature.

**Results.**

- Stored power rises with the strength of the added noise, by up to about
  ten times the value in the equilibrium bath in the main sweep and
  fourteen times at the best settings, to about 3.8 x 10^3 kT per second.
  At high noise bandwidth the bead behaves as if in a bath at a higher
  effective temperature, and output scales as the square root of the noise
  strength.
- The minimum power needed to measure, erase and control is estimated
  from the bound of Ehrich, Still and Sivak 2023 (drop in conditional
  entropy of the trap position given the bead position, per sampling
  interval). This estimate comes from simulation and analytical
  approximation, not from a measurement of the apparatus's consumption.
- The ratio of stored power to that minimum reached 48.5% in the
  experiment. The model predicts it exceeds one at stronger forcing,
  because the output keeps growing while the minimum control cost
  saturates.
- At low output a conventional strategy of dragging the bead upward is
  more efficient than ratcheting.

The discussion ties the result to Still 2020: an engine with its
controller at a lower temperature than its working medium can give net
work.

## What it leaves open

The regime where output exceeds the minimum control cost was not reached.
The comparison is with a theoretical minimum; the energy actually used by
the measuring and feedback apparatus is not part of the accounting. The
paper asks, and leaves open, whether feedback strategies can outperform
passive rectifiers.

## What it means for us

Our reading:

- This is the only experiment we found that Still co-authored on these
  results, and the only experimental test of the two-source condition for
  net gain. It tests the benefit side. No experiment was found that
  measures the 2012 nostalgia term itself.
- It supports K06's reading in a specific way. The return that grows is
  harvesting from a stronger source of fluctuations, and it grows with
  the source, at roughly constant information cost. Nothing in it is a
  saving from better prediction at fixed supply.
- The engine is run by an external computer-controlled feedback loop. It
  shows what a designed controller can do, and nothing about a
  self-organised one.
