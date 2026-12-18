---
key: lee2024-constructing-stability
citation: Lee E. D., Flack J. C., Krakauer D. C. "Constructing stability: optimal learning in noisy ecological niches." Proc. R. Soc. B 291 (2033), 20241606 (2024; online 30 October 2024). Preprint arXiv:2209.00476, titled "Outsourcing memory through niche construction" (v1 1 Sep 2022, v2 8 Jan 2023).
link: https://doi.org/10.1098/rspb.2024.1606
type: peer-reviewed
read: full main text of the published version, including footnotes, from the PubMed Central copy (PMC11606325); figures through captions; the electronic supplementary material was not read, so the derivation details it holds are reported as the authors' statements. Of the preprint v2, the significance statement, the section on costs and on outsourcing, and the discussion were read, because that material is not in the published main text.
checked: 2026-12-17 (L002; new note; lead supplied by the programme owner, citation confirmed here); 2026-12-18 (L004; section added on the preprint's appendices)
bears_on: [Q3, Q3.3, D004, K09, K10, environmental records, self-reinforcement]
---

## What it asks

How long should an organism's memory of a changing environment last, and
when should it invest in changing how fast the environment changes?

## What it shows and how

Source reports (published version):

- **Environment.** One binary variable with a bias toward one state; the
  bias has fixed magnitude and reverses sign with a fixed probability per
  step, so the environment stays correlated with its past over a
  persistence time.
- **Agent.** Reads the current bias through a sensor with Gaussian error
  set by a precision parameter, and keeps a running estimate that is a
  weighted sum of the new reading and the previous estimate (exponential
  forgetting). The weight defines a memory duration. The agent's behaviour
  is a probability distribution over the two states set by its estimate.
- **Performance.** The time-averaged Kullback-Leibler divergence, in bits,
  from the environment's distribution to the agent's. The authors relate
  zero divergence to proportional betting and read the divergence as the
  penalty relative to a perfect agent.
- **Result 1.** Divergence has a minimum at a finite memory duration. Memory
  helps most when the sensor is imprecise; forgetting helps most when the
  bias is strong.
- **Result 2, the scaling law.** For slow environments the optimal memory
  duration grows as the square root of the environment's persistence time,
  and the divergence at the optimum falls as the inverse square root. The
  argument: after each reversal the agent is wrong for about one memory
  duration, a cost per unit time proportional to memory duration squared
  over persistence time; while the environment is steady, averaging over a
  memory duration improves the estimate, a gain logarithmic in memory
  duration. Balancing the two gives the exponent. It is derived for memory
  much shorter than persistence and checked numerically; the authors say it
  holds for asymmetric and many-state environments and for other learning
  rules with a memory time scale and a proportional cost (details in the
  supplement, not read). They call the sublinearity an economy of scale.
- **Feedback.** The agent adds to or subtracts from the environment's
  switching probability by an amount that is largest when its estimate
  matches the environment and falls off with the squared mismatch. A sign
  parameter makes the agent a stabiliser (slows switching), a destabiliser
  (speeds it, at most doubling it) or passive. The form of this term is
  chosen, not derived. The same square-root law is reported with the
  feedback present.
- **Result 3, evolution of the feedback.** By an invasion argument that
  uses the convexity of divergence around the optimal memory (no simulated
  population dynamics in the main text): if all types share one
  environment, stabilisers can invade passive agents, and are then invaded
  in turn by passive agents with shorter memory that enjoy the slower
  environment without matching the stabilisers' optimum, until the
  stabilisers are gone; almost every pure population can be invaded by some
  other, and there is no generally stable outcome. If a stabiliser alone
  experiences the slower time scale it creates, stabilisers win, and they
  ratchet: slower is always better, and each step toward a slower
  environment makes a longer memory optimal. Destabilisers win only if they
  can impose the faster environment on everyone.
- **Result 4.** With lifetime proportional to the environment's persistence
  time and standard metabolic scaling, metabolic rate rises as the cube of
  persistence time while the learning penalty falls, so learning costs
  matter most for small, short-lived organisms.
- **Stated omissions.** No cost of measurement or of memory in the model
  (they say such costs exist and are folded loosely into the metabolic
  argument); feedback acts on the switching rate and not on the bias.

Source reports (preprint v2 only):

- A total cost adding to the divergence three weighted terms: a memory
  complexity term that falls as memory duration rises, a cost of stabilising
  proportional to how far the switching rate is moved, and a cost of sensor
  precision.
- With these, a gradient (adaptive-dynamics) calculation under perturbative
  approximations, in which a passive population is driven toward stronger
  stabilisation and lower sensor precision.
- The stated conditions for moving memory into the environment: when a
  brain is costly, the environment fluctuates quickly and is complex.

A small inconsistency in the published text: the discussion gives the
optimal divergence as proportional to the optimal memory duration, whereas
the result section and its equation give the inverse. The equation is taken
as the intended statement.

What is assumed about the organism (my reading): a one-parameter linear
filter; a fixed sensor; behaviour that matches probabilities; memory
duration already at its optimum when types compete; heredity and a
population; a hand-written rule by which fit to the environment changes the
environment's persistence. Nothing is stored in the environment that the
agent later reads: the environment has no trail variable.

## Added in L004: what the preprint's appendices say about a cost of memory

Read in L004: the preprint v2 (8 January 2023) from the arXiv PDF, Results
3 and 4 and SI Appendix C in full, Appendices A and B skimmed. The
published article's electronic supplement was not reached, so whether it
keeps this material is not known.

Source reports (preprint v2):

- **Two different things are called a cost of memory.** The first is
  metabolic: neural tissue needed for a longer memory, treated by a scaling
  argument from the literature on metabolic rates (Result 3) and never put
  into the competition between types. The second is a "complexity" cost
  used in the game, equal to log2(1 + 1/tau_m) for memory duration tau_m.
  It is largest for short memory and falls to zero as memory lengthens.
  The authors describe it as a cost of exploring more configurations in a
  short time, and say it is distinct from the cost of persistence.
- **Effect in the model.** Total fitness penalty is the divergence plus
  weighted complexity, stabilisation and sensory-precision costs. Appendix
  C states that, since the complexity term decreases with memory duration,
  adding it only moves the optimal memory to a larger value. Under
  perturbative assumptions (mutations of small effect, one type dominant,
  population always at its optimal memory) the gradient drives a passive
  population toward stronger stabilisation and lower sensory precision.
  On which way the complexity weight tips the contest between stabilisers
  and destabilisers the preprint is not consistent: the text says a large
  weight leaves stabilisers safe from invasion by destabilisers, and the
  caption of the corresponding figure says a high value favours
  destabilisers. I did not resolve this.

Our reading:

- **The one cost of memory that enters the feedback reinforces it.** It
  penalises short memory, so it pushes the same way as the ratchet. KL03's
  condition "no cost of memory" should be read as "no cost that rises with
  memory duration inside the model".
- **Whether a cost that rises with memory would stop the ratchet is not
  answered by the source.** The pieces are there: the benefit of a slower
  environment is a lower error that falls toward zero as the inverse
  square root of persistence, while the authors' own metabolic estimate
  rises with persistence. A falling benefit against a rising cost would
  give a finite end point. That is my inference from their two scalings,
  not a result of theirs, and they do not combine them in the game.
- The stabilisation cost is charged for how far the switching rate is
  moved, so in the preprint's game the stabiliser does pay for the
  feedback. The conclusion that private returns are needed is unchanged.

## What it leaves open

Costs of memory and sensing inside the model; a derivation of the feedback
term from any mechanism; what stops the ratchet (in the published model the
stabilising term can at most cancel the baseline switching rate); explicit
population dynamics; environments in which the agent's record is itself a
readable object.

## What it means for us

Our reading:

- **It is a close theoretical neighbour of self-reinforcement, and it
  should be an alert.** It contains a loop of the kind Q3 asks about: a
  good fit to the environment makes the environment more persistent; a more
  persistent environment makes longer memory optimal and lowers the error;
  a lower error strengthens the effect on the environment. The paper states
  when that loop runs (returns kept by whoever pays) and when it collapses
  (returns shared). The first condition is the same as the one K10 found
  for reinvestment.
- **Does memory grow, shrink or settle?** Under private returns the
  environment's persistence ratchets upward and optimal memory duration
  grows with it, as its square root. Under shared returns the ratchet runs
  backward and memory shortens to the passive optimum. With a fixed
  environment and no feedback, memory settles at the square-root optimum.
  No regime of unbounded growth is demonstrated: the ratchet is argued
  verbally and its end point is not analysed.
- **Substitute or complement?** In this model the two are both. A more
  persistent environment lowers the rate at which new information is
  needed (substitution: what the preprint calls outsourcing) and raises the
  duration over which internal memory should be kept (complement, but
  sublinear). Relative to the time scale of the environment, memory
  shrinks: the ratio of optimal memory to persistence falls as persistence
  rises.
- **What it is not.** The agent holds an estimate of the present state of a
  first-order Markov environment, so by K02 there is no reach beyond one
  step and nothing here is growth of reach. The gain from persistence is a
  lower error on a fixed one-bit variable, bounded below by zero: this is
  refinement within fixed capacity in the sense of K06, not access to
  further supply. Performance is an information penalty, not energy, and
  the link to persistence of the agent is assumed.
- For the programme: the square-root law is a ready-made prediction for
  I001-type measurements (memory time of a spot against correlation time of
  the feed), with the caveat that it is derived for an optimising agent and
  a spot is not optimising anything.
