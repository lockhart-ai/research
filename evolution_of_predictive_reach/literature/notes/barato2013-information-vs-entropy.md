---
key: barato2013-information-vs-entropy
citation: Barato, Hartich and Seifert. "Information-theoretic versus thermodynamic entropy production in autonomous sensory networks." Physical Review E 87, 042104 (2013). Preprint arXiv:1212.3186.
link: https://doi.org/10.1103/PhysRevE.87.042104 ; https://arxiv.org/abs/1212.3186
type: peer-reviewed (read as the arXiv preprint)
read: the ar5iv rendering through a tool's account, in two parts covering the whole text; equations as the tool reported them. The journal version was not opened
checked: 2026-12-18
bears_on: [Q1.3, Q2.1, L005]
---

## What it asks

Whether the rate at which an autonomous sensor obtains information about an
external process is limited by the rate at which the sensor dissipates free
energy.

## What it shows and how

Source reports:

- Setting: bipartite Markov processes in which an external variable drives
  an internal one. The information quantity is the rate of mutual
  information between the two trajectories; the thermodynamic one is the
  entropy production of the network.
- In a two-state toy model the entropy production diverges as the reverse
  rate goes to zero while the information rate stays finite; in another
  range the information rate is the larger.
- In a four-state model of a receptor and one downstream protein, the
  information rate grows with the receptor's effect on phosphorylation and
  comes to exceed the entropy production. With no such effect the
  information rate is zero while the network still consumes free energy.
- For networks obeying detailed balance, the information rate can be
  non-zero at zero entropy production when the external state changes the
  time scale of internal transitions without changing their ratios.
- The stated conclusion: there is no universal bound that holds the rate of
  obtaining information below the thermodynamic cost. The cost of erasure
  is not separately relevant in an autonomous network.
- The information rate is obtained numerically and through an analytic
  upper bound; an exact expression is left open.

## What it leaves open

Which quantity, if any, dissipation does bound. The authors' later paper
answers with the learning rate (`barato2014-learning-rate.md`), and that
answer is disputed (`brittain2017-learning-rate.md`).

## What it means for us

Our reading: the programme's sentence "The rate of acquiring information and
the rate of entropy production are distinct quantities" (leaf 1.3) is
accurate for this source and is its main result. The omitted condition is
which information rate: for the trajectory mutual information there is no
bound; for the learning rate there is one. The guide's check line ("an
information rate is not a power bill") agrees.
