---
key: barato2014-learning-rate
citation: Barato, Hartich and Seifert. "Efficiency of cellular information processing." New Journal of Physics 16, 103024 (2014). Preprint arXiv:1405.7241.
link: https://doi.org/10.1088/1367-2630/16/10/103024 ; https://arxiv.org/abs/1405.7241
type: peer-reviewed (read as the arXiv preprint)
read: first 100,000 characters of the ar5iv rendering through a tool's account: through part of Section 4. The adaptation model, its numbers and the conclusion were not read
checked: 2026-12-18
bears_on: [Q1.3, L005]
---

## What it asks

Whether some rate of information acquisition by a cell is bounded by the
free energy it dissipates.

## What it shows and how

Source reports:

- Setting: a bipartite Markov process at steady state; the external process
  is not affected by the internal one.
- The learning rate l_y is the rate at which jumps of the internal variable
  reduce the conditional Shannon entropy of the external variable given the
  internal one.
- Inequality (their Eq. 7): l_y <= sigma_y <= sigma, where sigma_y is the
  entropy production from internal jumps and sigma the total. An efficiency
  eta = l_y / sigma_y <= 1 follows.
- In a four-state model the efficiency tends to one as the external process
  slows (where the learning rate itself tends to zero) and to zero as it
  speeds up; at the maximum learning rate it tends to one half near
  equilibrium.
- For a single receptor of the Monod-Wyman-Changeux kind, learning can be
  non-zero with no dissipation inside the cell, because the external
  process does the work.
- The paper contrasts this with the earlier result that the trajectory
  mutual information rate is not bounded by entropy production.

## What it leaves open

From what was read: the efficiencies of the model with adaptation.

## What it means for us

Our reading: this is one side of the disagreement recorded in
`knowledge/Q1.3.md`. The inequality is a theorem within its assumptions. What
is disputed is whether the learning rate measures the quality of sensing.
