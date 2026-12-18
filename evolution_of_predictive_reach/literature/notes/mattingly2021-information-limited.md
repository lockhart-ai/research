---
key: mattingly2021-information-limited
citation: Mattingly H. H., Kamino K., Machta B. B., Emonet T. "Escherichia coli chemotaxis is information limited." Nature Physics 17, 1426-1431 (2021).
link: https://doi.org/10.1038/s41567-021-01380-3
type: peer-reviewed
read: full text (main text and methods of the author manuscript in PubMed Central, PMC8758097, retrieved through the PubMed connector; supplementary information not read; figures seen only as captions)
checked: 2026-12-18
bears_on: [Q6.2, Q1.1, L005]
---

According to PubMed Central, record PMC8758097, [DOI](https://doi.org/10.1038/s41567-021-01380-3).
Authors, volume and pages confirmed in the PubMed record (35035514).

## What it asks

How much information about the chemical signal a swimming E. coli cell
acquires, and whether that information limits how fast it climbs a gradient.

## What it shows and how

Source reports:

- **A derived bound.** For a run-and-tumble swimmer in a shallow gradient,
  drift speed v_d obeys
  v_d / v_0 <= f(theta) * sqrt( ln(2) * Idot / (12 D_r) ),
  where Idot is the transfer-entropy rate from signal to kinase activity in
  bits per second, v_0 the run speed, D_r the rotational diffusion
  coefficient and 0 <= f(theta) <= 1 a factor set by tumble rate, run
  fraction and tumble persistence (their Eq. 1). The square root is a
  property of this bound.
- **Measured inputs.** f(theta) = 0.531 +/- 0.005 for the median cell. From
  kinase responses and noise measured by FRET in immobilised cells (442 and
  262 cells) and from swimming statistics measured without a gradient, the
  information rate is computed as Idot = beta * g^2 with
  beta = 0.22 +/- 0.03 bits/s per mm^-2, g being the gradient steepness
  d(log c)/dx. The g^2 dependence comes from linear theory (signal power is
  proportional to g^2). The information rate was not measured separately in
  each gradient.
- **Measured performance.** Drift speed was measured by tracking cells in
  four static gradients, g = 0.1, 0.2, 0.3 and 0.4 per mm, all on a 100
  micromolar methyl-aspartate background. It rose linearly:
  v_d = chi * g with chi about 4.30 +/- 0.15 micrometres per second per
  mm^-1.
- **The relation.** Plotting v_d(g) against Idot(g) (their Fig. 3C) gives a
  curve of the same square-root form as the bound, because speed goes as g
  and information rate as g^2. The ratio to the bound is the efficiency
  eta = 0.65 +/- 0.05, independent of g in this regime. Equivalently about
  42% (eta squared) of the information in kinase activity is relevant and
  used. The abstract puts this as within a factor of two of the bound.
- **Magnitudes.** Information rates are of order 0.01 bits per second in
  gradients a centimetre long; the paper notes this is far below one bit per
  run.
- **Stated limits.** Linear theory, valid in shallow gradients only; signal
  statistics and kinase activity were measured in different cells; the bound
  depends on behavioural parameters, and the median laboratory cell tumbles
  more often than the optimum, which halves its bound.

## What it leaves open

No energy or power appears: the axes are speed and bits per second. One
background concentration and one attractant. Steeper gradients, where
feedback from behaviour onto the signal matters, are outside the theory.
Information is varied only by varying the gradient, so the environment is not
held fixed along the curve.

## What it means for us

Our reading:

- The programme's square-root statement is right in form, with two
  conditions it omits. The square root is the form of a derived upper bound,
  and along the measured curve it follows from linear response (speed
  proportional to g, information rate computed as proportional to g^2). It
  is not an empirical law found by measuring both axes independently at each
  point.
- The quantitative finding is the efficiency: about 65% of the bound over
  g = 0.1 to 0.4 per mm.
- The programme's caution that this is not the access curve of leaf 1.1 is
  correct. The curve is closer to K33 and KL05 in kind (a bound on
  performance as a function of bits) than to a power curve, and its
  dependence is a square root where KL05's bound is linear in bits. The two
  are not in conflict: different performance variables and settings.
