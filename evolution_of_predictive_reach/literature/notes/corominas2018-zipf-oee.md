---
key: corominas2018-zipf-oee
citation: Corominas-Murtra B., Seoane L. F., Solé R. V. "Zipf's law, unbounded complexity and open-ended evolution." J. R. Soc. Interface 15 (149), 20180395 (2018). arXiv:1612.01605 (v3 7 Aug 2018).
link: https://doi.org/10.1098/rsif.2018.0395
type: peer-reviewed
read: full main text of arXiv v3 (PDF text, sections I to V; figures through captions). The five appendices, which hold the proofs, were not read: the statements below whose proofs the text defers to the appendices are reported as the authors' claims. The journal version was not opened; a free copy is listed in PubMed Central (PMC6303796).
checked: 2026-12-17 (L002; new note)
bears_on: [Q3, Q4, definition of sustained accumulation, alert C4, K01]
---

## What it asks

Can open-ended evolution be defined formally, what statistical signature
would it leave, and what happens to information about the past in a system
that grows without bound?

## What it shows and how

Source reports:

- **Definition, in algorithmic terms.** The system at each step is a
  finite string; its history is the sequence of strings. Three postulates:
  the Kolmogorov complexity of the history per step never decreases
  (open-endedness); it exceeds any bound eventually (unboundedness); and
  each step minimises the conditional complexity of the new history given
  the old (heredity, which the authors call a least-action principle and
  which keeps successive states related). A stronger version applies the
  same three conditions to the state at each step instead of the history.
- **Statistical version.** The string at step n is treated as an outcome of
  a random variable over n states, one new state being added at each step.
  Complexity is replaced by Shannon entropy: entropy never decreases, is
  unbounded, and the conditional entropy of the next variable given the
  present one is minimised.
- **Solution.** The old states keep their relative probabilities, all
  scaled down by a common factor at each step, and the new state takes the
  remainder. The mutual information between consecutive steps is that
  factor times the present entropy. The authors state that the only
  asymptotic distribution satisfying the conditions is Zipf's law
  (probability inversely proportional to rank), and present Zipf's law as a
  necessary and not sufficient footprint of open-endedness.
- **Loss of information.** Because the scaling factors multiply, the
  mutual information between the variable at an early step and at a late
  step is bounded by a product that, with the normalisation of Zipf's law
  diverging, goes to zero. Their conclusion: in a statistical ensemble
  that grows open-endedly, no Shannon information about any fixed past
  stage survives in the long run, even though transmission from each step
  to the next is as high as the constraints allow.
- **Resolution offered.** By an argument the authors call informal: if the
  late string, in compressed form, is the early string followed by new
  material, the algorithmic mutual information between early and late
  strings stays equal to the complexity of the early string, however long
  the process runs. They conclude that Shannon information is of little use
  for understanding how memory of past states persists in open-ended
  systems, and that information in such systems is carried by generative
  rules that simple statistical models do not capture.
- **The authors' own qualifications.** The result concerns the structural
  complexity of the evolving entity and "does not invalidate" statistical
  treatments of information flows within a system. The framework may not
  cover exaptation or external abiotic drives. If a system shows Zipf's law
  and also conserves information, the statistics are a projection of
  non-statistical structure.

## What it leaves open

Whether real systems satisfy the postulates; any dynamics or mechanism (the
paper is about conditions and consequences); any role for an environment;
any thermodynamics.

## What it means for us

Our reading:

- **What exactly is claimed.** Not that Shannon information cannot grow:
  in their statistical version the entropy of the system grows without
  bound by construction. The claim is that the mutual information between
  the system's own state distribution now and at a fixed earlier time
  decays to zero, when the system is described as a single random variable
  over an ever-growing set of states evolving under their minimal-change
  rule.
- **Does it apply to predictive information held by a subsystem about its
  environment?** Not directly. Three differences. (1) Their two variables
  are the same system at two times; ours are a subsystem and its
  environment. (2) Their loss is over an unbounded lag, with one-step
  transmission remaining high; our q is a one-step quantity, between the
  subsystem now and the environment at the next step. (3) Their result
  depends on describing the whole system by one distribution over types
  whose support grows by one per step; nothing in it constrains mutual
  information between two coupled processes. The authors' own caveat about
  information flows says as much.
- **Where it does touch the programme.** (a) If "sustained accumulation"
  were defined as the subsystem's own information content growing without
  bound, this paper shows that such growth, in ensemble terms, is
  compatible with complete loss of the early record; so accumulation should
  be defined on what is held about the environment, as the programme does,
  and not on the size of the state. (b) K01 already bounds q by the
  environment's own one-step predictability, so unbounded growth of q needs
  an environment whose predictable structure is itself unbounded; this
  paper's "new state at every step" is one abstract picture of such an
  environment, and in that picture what is known about old states is
  diluted as new ones arrive. A subsystem tracking an open-ended
  environment would face that dilution. This is an inference of ours, not
  a result of the paper. (c) It is a reminder that a frequency-based
  estimator of information sees ensemble statistics and can miss structure
  carried by rules; relevant to `lib/` when the state space is growing.
- Alert C4 should be narrowed accordingly.
