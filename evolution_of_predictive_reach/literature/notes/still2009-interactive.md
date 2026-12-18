---
key: still2009-interactive
citation: Still S. "Information-theoretic approach to interactive learning." EPL (Europhysics Letters) 85, 28005 (2009).
link: https://doi.org/10.1209/0295-5075/85/28005
type: peer-reviewed
read: full text of the arXiv version, arXiv:0709.1948v2 (8 February 2009), which carries the journal reference. The journal page was not opened.
checked: 2026-12-17
bears_on: [Q4.2, Q3.1, D004]
---

## What it asks

If a learner's only goal is predictive power, and its actions change what
it will observe, what are the least complex world model and the least
complex action policy that reach that goal?

## What it shows and how

What the paper states. This is information theory with no thermodynamics.

**Setting.** A learner maps its available history h (the current
observation, and possibly earlier observations, states and actions) onto
an internal state s by p(s | h), and onto an action a by p(a | h). State
and action are independent given the history. The internal state does not
change the world's statistics; the action does. The future z is the
observation sequence after the action. The distributions p(z | h, a) and
p(h) are taken as known.

**Principle (assumed, not derived).** Choose p(s | h) and p(a | h) to
maximise I[{s, a}; z] - lambda I[s; h] - mu I[a; h].

**Results.**

- The optimal policy is a Boltzmann-like distribution over actions with an
  "energy" that has two terms (Eqs. 5, 6). The first favours actions that
  make the future match what the internal state predicts, which the paper
  relates to control. The second favours actions that make the future
  differ from its average, which the paper relates to exploration.
- The optimal model has the same form with a relative-entropy energy
  (Eqs. 14, 15). The two are solved together by iteration.
- In the limit of no complexity penalty both maps become deterministic.
  The exploration term remains in the deterministic policy (Eq. 21), so
  exploration is not the same thing as randomness in the policy.
- With no constraint on the number of states, the deterministic model
  partitions histories into classes with the same conditional future
  under the optimal policy. Without actions this recovers the causal
  states of computational mechanics. With actions the partition depends
  on the policy.

## What it leaves open

Named by the paper: continuous acting and sensing; planning of sequences
of future actions; estimation of the distributions from finite data;
multiple agents; and other constraints such as energy consumption, which
it says are relevant to animal behaviour and are not included.

## What it means for us

Our reading:

- This is the only paper in the set that treats a learner whose actions
  change its environment, and it does so with a postulated objective.
  Predictive power is the goal by assumption, and complexity is measured
  as a coding rate with no physical cost attached.
- No later paper by Still that we read derives this objective, or the
  balance of control and exploration, from a thermodynamic bound. The
  thermodynamic papers (2012, 2020, 2022) either exclude feedback or reset
  the system each cycle. Ehrich, Still and Sivak 2023 say that recursive
  update rules with lower dissipation are "linked to" this class of
  methods and cite this paper, a 2014 review and an unpublished
  manuscript; the link is not derived there.
- The policy-dependent partition of histories says that a learner which
  alters its environment changes which distinctions about the past are
  worth keeping. That may bear on D004 (a trace left in the environment as
  a record), though the paper has no environment-held record in it.
- The 2012 paper cites this one for the kind of inference that efficiency
  calls for (most predictive power at a given memory).
