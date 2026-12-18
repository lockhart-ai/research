---
key: chiuchiu2018-remembering-bit
citation: Chiuchiu D., Lopez-Suarez M., Neri I., Diamantini M. C., Gammaitoni L. "Cost of remembering a bit of information." Physical Review A 97, 052108 (2018). Preprint arXiv:1703.05544. The journal reference is taken from a search-result title; the journal page was not opened.
link: https://arxiv.org/html/1703.05544
type: peer-reviewed (read as the arXiv preprint)
read: full text of the arXiv HTML rendering through a tool's account; figures as captions; equations as the tool reported them
checked: 2026-12-18
bears_on: [Q1.3, Q5, L005]
---

Found during L005 in a search for the cost of holding a record. Not in the
reference guide.

## What it asks

What it costs, at minimum, to keep one bit for a given time with a given
probability of losing it, when the bit is kept by periodic refresh.

## What it shows and how

Source reports:

- The bit is the sign of a coordinate in a symmetric double-well potential
  with thermal noise (overdamped dynamics, one bath). Remembering means
  refreshing every interval t_R: the distribution in the occupied well,
  which has spread from width sigma_i to sigma_f, is squeezed back to
  sigma_i. There is no error correction.
- Probability of loss over a storage time t with refresh interval t_R:
  P_E = 1 - [1 - P_0(t_R)]^(t / t_R), where P_0 is the chance of being in
  the wrong well at a refresh. A longer lifetime or a smaller error demands
  a shorter refresh interval.
- In the harmonic approximation
  sigma_f^2 = sigma_w^2 + exp(-t_R / tau_w) (sigma_i^2 - sigma_w^2),
  with sigma_w the equilibrium width and tau_w the relaxation time in a
  well. Minimum heat over the lifetime (their Eq. 7):
  Q_m = (t / t_R) k_B T ln(sigma_f / sigma_i), reached quasi-statically.
- As reported, the cost falls as the refresh interval shortens, vanishes as
  sigma_i approaches sigma_w, and diverges at the largest interval the error
  target allows. Finite protocol time and friction add to it in practice.
- A quantum limit on how narrow the distribution can be made caps the
  lifetime for a given device (about two years at an error of 1e-6 in their
  example).
- An experiment with a micro-cantilever measures the heat of one refresh
  approaching the bound as the protocol slows.

## What it leaves open

Error correction; more than one bit; noise other than thermal; the cost of
the read-out and control that perform the refresh.

## What it means for us

Our reading, including a calculation that is ours and not the paper's:

- This is a result of the kind `knowledge/Q1.3.md` lists as absent: a cost
  of holding as a function of lifetime and error, for one implementation.
- It does not give a universal price. A barrier high enough needs no
  refresh at all, and the refresh cost has no fixed floor.
- Our calculation from the two formulas above, not checked against the
  paper: dividing Q_m by t and letting t_R go to zero gives an average
  power k_B T (sigma_w^2 - sigma_i^2) / (2 tau_w sigma_i^2). So holding a
  distribution narrower than its equilibrium width costs a steady power set
  by how much narrower and by the relaxation time, and holding it at the
  equilibrium width costs nothing. The tool's account says the cost "tends
  to zero" for short intervals; that fits the per-refresh heat, and may or
  may not be what the paper says of the total. A person should check this
  against the paper before it is used.
- Bears on proposal N003 (remember or look again) as a candidate holding
  price for an internal record.
