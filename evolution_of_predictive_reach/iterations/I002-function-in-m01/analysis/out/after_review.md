# I002: quantities asked for by the review

From `analysis/after_review.py`. Not pre-registered. Brackets are 95% intervals over histories (Student t).

## A. Substrate on the ring just after a record substitution

Mean of u over the ring in the first frame of each arm (after the substitution, before the first step).

### D1 (untouched run: 0.403)

| r kept | twin donor | independent donor | independent relative to twin |
| --- | --- | --- | --- |
| none (whole ring) | 0.399 | 0.402 | +1.8% [-7.7, +11.2] |
| 0 | 0.390 | 0.330 | -14.5% [-21.6, -7.5] |
| 1 | 0.389 | 0.305 | -20.8% [-26.7, -15.0] |
| 2 | 0.388 | 0.296 | -23.2% [-28.4, -18.0] |
| 4 | 0.386 | 0.296 | -22.8% [-27.5, -18.2] |
| 8 | 0.386 | 0.314 | -18.2% [-22.1, -14.3] |

### D3 (untouched run: 0.490)

| r kept | twin donor | independent donor | independent relative to twin |
| --- | --- | --- | --- |
| none (whole ring) | 0.486 | 0.499 | +2.7% [-0.8, +6.2] |
| 0 | 0.463 | 0.432 | -6.6% [-9.9, -3.2] |
| 1 | 0.455 | 0.408 | -10.4% [-13.7, -7.1] |
| 2 | 0.451 | 0.394 | -12.6% [-15.8, -9.4] |
| 4 | 0.449 | 0.385 | -14.1% [-16.9, -11.3] |
| 8 | 0.456 | 0.405 | -11.0% [-13.2, -8.9] |

## B. Pulses counted at the fork in the transplant arms

A pulse is a run of cells with v > 0.1. Region-wise transplants cut pulses at region edges; each piece counts.

### D1, forks inside an interval

| Arm | pulses at the fork | at t = 10 | at t = 20 | share in currently-high regions at the fork | at t = 20 | lineage survival to 200 as stored |
| --- | --- | --- | --- | --- | --- | --- |
| untouched | 57.3 | 57.3 | 57.5 | 0.831 | 0.844 | 0.880 |
| twin | 57.8 | 57.8 | 57.8 | 0.835 | 0.848 | 0.880 |
| indep | 58.7 | 58.8 | 59.1 | 0.525 | 0.526 | 0.649 |
| shuf | 65.9 | 61.9 | 61.4 | 0.496 | 0.496 | 0.589 |
| lm | 64.8 | 60.0 | 59.1 | 0.781 | 0.838 | 0.796 |

lm: if its extra pieces at the fork all end at once and everything else survives as in the twin arm, its stored lineage survival would be 0.880 x 57.8 / 64.8 = 0.785 (using the count at t = 20 for the pieces that are pulses: 0.880 x 59.1 / 64.8 = 0.802); stored: 0.796.

shuf: if its extra pieces at the fork all end at once and everything else survives as in the indep arm, its stored lineage survival would be 0.649 x 58.7 / 65.9 = 0.579 (using the count at t = 20 for the pieces that are pulses: 0.649 x 61.4 / 65.9 = 0.605); stored: 0.589.

### D3, forks inside an interval

| Arm | pulses at the fork | at t = 10 | at t = 20 | share in currently-high regions at the fork | at t = 20 | lineage survival to 200 as stored |
| --- | --- | --- | --- | --- | --- | --- |
| untouched | 40.4 | 39.3 | 38.6 | 0.533 | 0.580 | 0.780 |
| twin | 41.0 | 40.2 | 39.5 | 0.539 | 0.581 | 0.779 |
| indep | 39.5 | 38.8 | 38.3 | 0.499 | 0.508 | 0.785 |
| shuf | 45.1 | 42.0 | 41.4 | 0.488 | 0.483 | 0.704 |
| lm | 44.8 | 41.4 | 39.9 | 0.544 | 0.590 | 0.704 |

lm: if its extra pieces at the fork all end at once and everything else survives as in the twin arm, its stored lineage survival would be 0.779 x 41.0 / 44.8 = 0.712 (using the count at t = 20 for the pieces that are pulses: 0.779 x 39.9 / 44.8 = 0.694); stored: 0.704.

shuf: if its extra pieces at the fork all end at once and everything else survives as in the indep arm, its stored lineage survival would be 0.785 x 39.5 / 45.1 = 0.688 (using the count at t = 20 for the pieces that are pulses: 0.785 x 41.4 / 45.1 = 0.721); stored: 0.704.

## C. The ring's own seam under the travelling drive

The pattern enters the ring at x = 0. In every untouched run the first window therefore has an upstream neighbour unrelated
to what will arrive, and the last window a downstream neighbour unrelated to what has left: the comb's roles U and D,
in place since time zero. Untouched arms, pulses per window, time average over (0, 400]; interior = windows 2 to 29.

| Zone of the window | interior | first window | first minus interior, % of interior | last window | last minus interior, % of interior |
| --- | --- | --- | --- | --- | --- |
| whole window | 0.970 | 1.208 | +25% [+7, +42] | 1.284 | +32% [+12, +52] |
| upstream 10 length units | 0.412 | 0.640 | +55% [+31, +80] | 0.464 | +13% [-9, +35] |
| downstream 10 length units | 0.358 | 0.375 | +5% [-21, +30] | 0.565 | +58% [+17, +99] |

First minus last, whole window: -8% [-33, +17] of the interior value.

Pulses on the ring, untouched runs, mean over (0, 200]: travelling drive 31.7 (s.d. over histories 4.1), unstructured drive 39.5 (s.d. 2.2). The feed has the same statistics at every point under both. Travelling relative to unstructured: -20%.

## D. Constant drive, independent minus twin, pulse count over (0, 200]

| Set | histories | pulses | percent of the twin arm | positive, negative |
| --- | --- | --- | --- | --- |
| pre-registered 6 | 6 | +0.98 [+0.17, +1.80] | +1.41% [+0.24, +2.59] | 6, 0 |
| post hoc 24 | 24 | +0.41 [-0.58, +1.40] | +0.59% [-0.81, +1.99] | 14, 10 |
| reviewer's 96 | 96 | -0.13 [-0.61, +0.34] | -0.19% [-0.87, +0.49] | 46, 50 |
| all | 126 | +0.02 [-0.38, +0.43] | +0.03% [-0.55, +0.61] | 66, 60 |

## E. Markov drive: forks at a switch instant against forks inside an interval

Independent minus twin, pulse count over (0, 200]. 'Donor difference at the fork' is the pulse number of the independent donor
minus that of the twin donor in the first frame; its expectation is zero. The last column is the intercept of a straight-line
fit of the per-history effect on that difference, that is, the effect at equal donor pulse numbers (post hoc adjustment).

| Set | histories | twin count | effect, pulses | effect, % of twin | donor difference at the fork | correlation | effect at equal donor numbers |
| --- | --- | --- | --- | --- | --- | --- | --- |
| switch instant, builder (post hoc) | 12 | 60.1 | -13.12 [-16.75, -9.48] | -21.8% [-27.9, -15.8] | -1.77 (s.d. 9.4) | 0.97 | -12.06 [-12.97, -11.16] pulses, -20.1% [-21.6, -18.6] |
| switch instant, reviewer | 8 | 54.2 | -7.12 [-10.68, -3.57] | -13.2% [-19.7, -6.6] | +4.12 (s.d. 5.5) | 0.91 | -10.01 [-12.11, -7.90] pulses, -18.5% [-22.4, -14.6] |
| switch instant, both | 20 | 57.8 | -10.72 [-13.47, -7.96] | -18.6% [-23.3, -13.8] | +0.59 (s.d. 8.4) | 0.95 | -11.11 [-12.01, -10.20] pulses, -19.2% [-20.8, -17.7] |
| inside an interval, pre-registered | 12 | 57.8 | -11.61 [-15.14, -8.07] | -20.1% [-26.2, -13.9] | +0.90 (s.d. 10.2) | 0.93 | -12.06 [-13.41, -10.72] pulses, -20.9% [-23.2, -18.5] |

Builder's against reviewer's switch-instant histories, effect in pulses, Welch test: t = -2.68, p = 0.015. All 20 switch-instant histories against the 12 inside-interval ones: t = 0.43, p = 0.67.

