---
key: takahashi2026-physical-intelligence
citation: Takahashi and Hayashi. "Thermodynamic Limits of Physical Intelligence." Preprint arXiv:2602.05463v1 [cs.LG], 5 February 2026.
link: https://arxiv.org/abs/2602.05463
type: preprint, version 1, not peer reviewed
read: the whole text (13 pages), from the PDF the programme owner supplied on 19 December 2026, as extracted text; equations as extracted
checked: 2026-12-19
bears_on: [Q1.4, Q5, N002, I010, D015, KL01, KL07]
---

## What it asks

How to define and report the energy efficiency of an intelligent system in
bits per joule, and which thermodynamic limits apply under which accounting
conventions. It is a proposal for metrics and a reporting checklist for AI
systems. It contains no model, no dynamics and no data.

## What it shows and how

Source reports:

- **Two metrics.** Learning: "thermodynamic epiplexity per joule", the
  information newly encoded in an agent's internal state W about a latent
  environment variable Z, per joule measured inside a stated boundary. The
  newly acquired information in an episode is defined as the conditional
  mutual information I(W_post ; Z | W_pre), which cannot be negative.
  Control: "empowerment per joule", the capacity of the channel from an
  agent's actions to its later observations over a fixed horizon, per
  expected energetic cost (capacity per unit cost).
- **Energy accounting (their equation 1).** Measured energy consumed equals
  heat dissipated plus change in internal energy plus exported work plus
  energy stored. Substituting measured energy for dissipated heat is a
  reporting convention unless the other terms are shown to be negligible.
- **A bound on learning (their Lemma 1 and Corollary 1).** Restating Goldt
  and Seifert 2017: for a learner driven by a data stream, with learner and
  data forming a bipartite Markov process and the learner obeying local
  detailed balance, the information the learner acquires about the data in
  an episode is at most (change in the learner's entropy + heat/T) /
  (k_B ln 2). Because Z reaches the learner only through the data, the same
  bound holds for information about Z. In a closed cycle, where the
  learner's entropy change is zero, this is the Landauer scale: at most
  1/(k_B T ln 2) bits per joule of dissipated heat.
- **The bound fails with an open boundary (their Proposition 1).** If an
  n-bit blank register enters the boundary already initialised, and its
  preparation is not charged, a logically reversible copy writes all of Z
  into it with arbitrarily small dissipation inside the boundary.
  Information gained and heat dissipated inside the boundary are then
  unrelated. Their Remark 2: the missing cost is the blank memory; and the
  reversible limit needs vanishing speed, so bits per joule should be
  reported with time or power.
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

1. **It does not touch the fundamental question and is no threat to
   novelty.** It is about how to report efficiency, for AI systems. No
   alert is raised.
2. **The open-boundary result is a caution for I010.** In the proposed
   reactor a structure gains internal states by variation, and an added
   state is fresh memory. Its only charge is a higher price for a copy,
   set by hand; there is no heat accounting and no charge for resetting or
   maintaining a state. By their Proposition 1, in such a system
   information held and dissipation inside the boundary need not be linked
   at all. I010 therefore cannot say anything about information per unit
   dissipation, and the proposal now says so.
3. **It supports two corrections already made after review.** That the
   direction of total dissipation depends on the boundary and on the fate
   of captured work; and that a bound on returns at one temperature is a
   statement about a whole engine at steady state. Their closed-cycle
   condition (no net change in the system's entropy) is the same kind of
   qualifier. Relevant to the ledger wording still owed for D015, KL01 and
   KL07.
4. **The conditional definition of newly acquired information** is a
   candidate way to state progressive accumulation in increments. It is
   the same move as "information beyond the last form" in I010. It differs
   from the programme's quantity in its target: a latent variable of the
   environment, not a declared future. In `hidden_regime` the two are
   close, since the regime is what makes the future predictable. Recorded
   as an alternative observable, not adopted.
5. **Empowerment per unit cost** is a candidate observable for the
   environment's side of the relationship (N002) and for the exercise of a
   capability as distinct from its possession. Not for this iteration.
6. **Goldt and Seifert's bound** complements Still's: Still says the
   non-predictive part of a record is wasted; this caps the whole of what
   is learned by what is dissipated. It is in our bibliography and has not
   been read in full. It should be, before any model with heat accounting
   is proposed.

## A citation to check before citing through this paper

Its reference [4] gives the title "Thermodynamic efficiency of learning a
rule in neural networks" with the volume and page of Physical Review
Letters 118, 010601. Those are two different papers by Goldt and Seifert in
2017. Physical Review Letters 118, 010601 is "Stochastic Thermodynamics of
Learning" (arXiv:1611.09428; this is the entry `goldt2017` in our
bibliography). "Thermodynamic efficiency of learning a rule in neural
networks" is in New Journal of Physics (https://doi.org/10.1088/1367-2630/aa89ff,
arXiv:1706.09713); its abstract states the bound for batch and online
learning. Confirmed from the arXiv and publisher records on 19 December
2026; neither full text has been read by us.
