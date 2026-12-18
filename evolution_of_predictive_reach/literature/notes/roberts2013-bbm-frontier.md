---
key: roberts2013-bbm-frontier
citation: Roberts. "A simple path to asymptotics for the frontier of a branching Brownian motion." The Annals of Probability 41 (5), 3518-3541 (2013). Preprint arXiv:1106.4771.
link: https://doi.org/10.1214/12-AOP753 ; https://ar5iv.arxiv.org/html/1106.4771
type: peer-reviewed (read as the arXiv preprint)
read: first 100,000 characters of the ar5iv rendering through a tool's account: introduction, theorem statements and the start of the proofs
checked: 2026-12-18
bears_on: [Q4.1, Q6.4, L005]
---

## What it asks

Where the right-most particle of a branching Brownian motion is at large
times, by a shorter proof than the original.

## What it shows and how

Source reports:

- Model: one particle starts at the origin and moves as a standard Brownian
  motion; each particle, after an independent exponential time of rate one,
  is replaced by two at its position. M_t is the position of the right-most
  particle at time t.
- Theorem 1, credited to Bramson: the median of M_t is
  sqrt(2) t - (3 / (2 sqrt(2))) log t + O(1).
- Theorem 2: almost surely, (M_t - sqrt(2) t) / log t has lower limit
  -3 / (2 sqrt(2)) and upper limit -1 / (2 sqrt(2)); the analogue for
  discrete-time branching random walks is credited to Hu and Shi.
- The leading linear term is credited to Kolmogorov and co-authors.

## What it leaves open

Nothing about selection, bounded populations or heritable traits: this is a
probability paper. The population grows exponentially without limit.

## What it means for us

Our reading: the guide's line is accurate (the paper reports Bramson's
result for the median position of the leading particle). It supports leaf
4.1's "Direction" point and dead end X01: with unbiased variation and
branching alone, the extreme advances linearly in time. The condition to
carry is the model's: unlimited exponential growth in numbers and no cost
to position. The comparison leaf 4.1 asks for (matched population history)
is exactly what this model lacks, so the theorem is a warning and not the
null distribution itself.
