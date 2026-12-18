---
key: sowinski2023-semantic-forager
citation: Sowinski D. R., Carroll-Nellenback J., Markwick R. N., Piñero J., Gleiser M., Kolchinsky A., Ghoshal G., Frank A. "Semantic information in a model of resource gathering agents." PRX Life 1, 023003 (2023). arXiv:2304.03286.
link: https://doi.org/10.1103/PRXLife.1.023003
type: peer-reviewed
read: full text of arXiv v2 through a fetch tool's account of the PDF. Numbers below should be checked against the paper before reuse.
checked: 2026-12-17
bears_on: [next iteration (function), Q1.1, Q1.2, Q3.1, Q0.1, D004]
---

## What it asks

How much of the information an agent takes from its environment does it need
in order to stay alive, when the Kolchinsky-Wolpert definition of semantic
information is applied to a concrete model?

## What it shows and how

Source reports:

- **Model.** A forager with a fuel reserve that drains at a metabolic rate,
  a sensor of finite range, and hand-written movement rules, in a field of
  resources that appear and decay. Viability is the expected lifetime.
- **Intervention.** The sensor's reported direction is blurred by a noise
  parameter; the transfer entropy from resource direction to heading falls
  as the noise rises.
- **Result.** Lifetime stays near its noiseless value until the noise
  reaches a critical value set by the ratio of collection radius to sensing
  radius, then falls sharply. The corresponding information level (about
  3.6 bits for their geometry) is called the semantic threshold; viability
  gained per bit peaks there. The threshold depends on geometry and not on
  speed or metabolic rate, which change only the height of the plateau.
- The full Kolchinsky-Wolpert state space was too costly, so a reduced set
  of variables was used.
- The forager's depletion of the field is kept small by construction
  (sensing area much smaller than the domain) and is not analysed as memory
  or information; depleted regions are mentioned only as what triggers
  switching in alternative movement strategies.

## What it leaves open

How agents arise is outside the paper; the authors remark that hurricanes
and cells are both driven far-from-equilibrium systems and only one is an
agent, and suggest the threshold as a tool for that question. Thermodynamic
cost, accumulation of semantic information, and strong back-reaction on the
environment are named as future work.

## What it means for us

Our reading:

- This is the established method for the function step: a pre-specified
  scrambling intervention and a viability curve against information. It has
  been carried out for a designed forager, and separately for a simulated
  chemotactic bacterium (Brand et al. 2024, arXiv:2402.18465, preprint, read
  in part), and in both the curve is a plateau with a threshold.
- A threshold-shaped viability curve bears on Q3.1's premise that the best
  payoff is concave in the information budget. The two statements are not
  the same object (the programme's is an optimum over mixed strategies; this
  is one family of interventions), so this is a question to settle and not a
  contradiction.
- The environmental record was deliberately suppressed here, so D004's
  question is untouched by this line of work.
