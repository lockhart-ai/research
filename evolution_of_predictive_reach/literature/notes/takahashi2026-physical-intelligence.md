---
key: takahashi2026-physical-intelligence
citation: Takahashi and Hayashi. "Thermodynamic Limits of Physical Intelligence." Preprint arXiv:2602.05463v1 [cs.LG], 5 February 2026.
link: https://arxiv.org/abs/2602.05463
type: preprint, version 1, not peer reviewed
read: v1 in full (13 pages), with a separate check of v2 Lemma 1, footnote 4 and Corollary 1 and the primary derivations cited below
checked: 2026-12-19
bears_on: [Q0.1, Q1.3, Q1.4, Q2.3, Q5, N002, I010, D015, KL01, KL07, C27]
---

## What it asks

How to define and report the energy efficiency of an intelligent system in
bits per joule, and which thermodynamic limits apply under which accounting
conventions. It is a proposal for metrics and a reporting checklist for AI
systems. It leaves the dynamics of accumulation open.

## What it shows and how

Source reports:

- **Two metrics.** Learning is reported as "thermodynamic epiplexity per
  joule". The authors define the numerator for one episode as the
  nonnegative conditional mutual information $I(W_{\rm post};Z\mid W_{\rm pre})$ about
  a specified latent environment variable Z. The denominator is energy
  measured within a stated boundary.
  The control metric measures the capacity of the channel from an
  agent's actions to its later observations over a fixed horizon, per
  expected energetic cost (empowerment per joule).
- **Energy accounting (their equation 1).** Measured energy consumed equals
  heat dissipated plus change in internal energy plus exported work plus
  energy stored. Substituting measured energy for dissipated heat is a
  reporting convention unless the other terms are shown to be negligible.
- **Proposed bound on learning.** Lemma 1 in [v1, Eq. 10](https://arxiv.org/pdf/2602.05463v1#page=5)
  and [v2, Eq. 12](https://arxiv.org/pdf/2602.05463v2#page=7) bounds
  $I(W_{\rm post};X\mid W_{\rm pre})$ by $(\Delta S_{\rm sys}+Q_{\rm diss}/T)/(k_B\ln 2)$. The
  assumptions are bipartite Markov dynamics and local detailed balance
  for the learner. The footnotes use the marginal entropy of W. Given
  this inequality and $Z\to X\to W_{\rm post}$ conditional on $W_{\rm pre}$,
  Corollary 1 applies data processing. With zero entropy change it gives
  a Landauer-scale benchmark for dissipated heat.
  See item 3 under “Our reading” for the scope of the benchmark.
- **An open boundary (Proposition 1).** If an
  n-bit blank register enters the boundary already initialised, and its
  preparation is not charged, a logically reversible copy writes all of Z
  into it with arbitrarily small dissipation inside the boundary.
  In-boundary heat alone then provides no such cap. Remark 2 identifies
  the omitted preparation and the vanishing speed of the reversible limit.
  The authors recommend reporting duration or power with bits per joule.
- **A combined budget (their equation 19).** Information gained by the
  agent plus control information imposed on the environment is at most of
  the order of total entropy production / (k_B ln 2) in a closed cycle. They
  state that this is a yardstick and not a universal identity.
- **Still et al. 2012** is cited in one sentence, as relating dissipation to
  stored non-predictive information.
- When Z is not available they recommend a description-length measure
  under a compute budget (Finzi et al. 2026, not read by us) as an
  operational substitute, without claiming it equals the mutual
  information.

## What it leaves open

- Why information would accumulate at all. Nothing here is a mechanism.
- Any system in which the quantities are computed.
- The choice of Z, which they treat as part of a benchmark's specification.
- Whether the combined budget holds beyond the stated simplifications.

## What it means for us

Our reading:

1. **Scope.** The paper proposes efficiency measures. It leaves the
   mechanism of accumulation open. [C27](../alerts.md) concerns the
   proposed bound and how to measure a retained record.
2. **Open boundaries.** Proposition 1 concerns bringing in a prepared
   blank register. In I010 the price of copying increases with the number
   of possible states. This is a model charge. The reactor specifies no
   physical memory implementation or heat ledger. Retain the warning
   about uncounted preparation costs. I010 cannot test a bound in bits
   per joule of heat.
3. **Conditional acquisition can exceed the change in information held.**
   Two readings can reveal a change of state that neither reading
   reveals alone. In the [finite example](../../theory/retained-information.md)
   $X=Z$. Both conditional quantities are 0.091305 bits, with zero
   heat and zero change in the learner’s marginal entropy. This refutes
   Lemma 1 as stated. The proposed heat benchmark for acquired information
   also fails for this example. [Corollary 1 in v2](https://arxiv.org/html/2602.05463v2)
   explicitly assumes the lemma’s inequality. The implication and its data
   processing step survive, but the physical assumptions alone do not
   establish the premise. For a static target, the change in information
   held here is zero. The gap is exactly $I(W_{\rm pre};Z\mid W_{\rm post})$.
4. **I010 asks a different question.** Its diagnostic conditions on the
   last fuel form and targets the next one. It asks whether the state
   adds predictive information given that form. The main score uses the
   present state alone. Neither score is a sum of episode increments.
5. **Empowerment** describes possible control under an action channel.
   Consequential use of a specific record requires an intervention.
6. **Primary source check.** [Goldt and Seifert, supplement S29–S30](https://arxiv.org/pdf/1611.09428#page=8)
   use static labels to integrate a thermodynamic learning rate into
   changes of mutual information for individual weights. That argument
   does not identify those changes with the conditional quantity in
   Lemma 1. [Barato, Hartich and Seifert, §V](https://arxiv.org/pdf/1212.3186#page=5)
   give the equilibrium mechanism behind the example. Their quantity is
   a trajectory information rate. We checked these sections on 19 December
   2026. Neither calculation prices arbitrary predictive memory.
7. **Accounting boundary.** D015, KL01 and KL07 distinguish a transfer
   between reservoirs from free energy maintained in a structure. State
   the boundary and where the captured work goes before comparing either
   quantity with dissipated heat.

## Which Goldt and Seifert paper?

Reference [4] in v1 gives the title "Thermodynamic efficiency of learning a
rule in neural networks" with the volume and page of Physical Review
Letters 118, 010601. Those are two different papers by Goldt and Seifert in
2017. Physical Review Letters 118, 010601 is "Stochastic Thermodynamics of
Learning" (arXiv:1611.09428; this is the entry `goldt2017` in our
bibliography). "Thermodynamic efficiency of learning a rule in neural
networks" is in New Journal of Physics (https://doi.org/10.1088/1367-2630/aa89ff,
arXiv:1706.09713); its abstract states the bound for batch and online
learning. The supplement of the PRL and the abstract of the NJP paper
were checked separately on 19 December 2026.
