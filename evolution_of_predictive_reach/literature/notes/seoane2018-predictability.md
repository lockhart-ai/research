---
key: seoane2018-predictability
citation: Seoane L. F., Solé R. V. "Information theory, predictability and the emergence of complex life." R. Soc. Open Sci. 5, 172221 (2018).
link: https://doi.org/10.1098/rsos.172221
type: peer-reviewed
read: full text of the published article, from the local copy supplied by the programme owner (PDF text; figures through captions only; equations partly garbled in extraction, see the remark on Figure 8). Guide key `seoane2018`.
checked: 2026-12-18 (L004; new note)
bears_on: [Q3.1, Q3.2, Q3.3, Q1.1, P01 to P04, AP1 (archive)]
---

## What it asks

Can the gain from predicting an environment outweigh the cost of the
machinery that predicts, so that selection favours more complex replicators
in some environments?

## What it shows and how

Source reports:

- **Agents.** An "n-guesser" holds a string of n bits and tries to match n
  consecutive bits of an environment. It pays a cost c for every bit it
  attempts and receives a reward r for every bit it gets right. With
  alpha = c/r, it has a positive balance when its average hit rate exceeds
  alpha. On a wrong guess it restarts its string from the beginning; that
  is its only reaction.
- **The inference is given, not found.** For each environment the guesser's
  string is set to the best one available at its size: the most frequent
  bit, then the bit that most often follows it, and so on. The authors say
  they study the limits set by the environment and the cost, not how those
  limits are reached.
- **Environments.** A tape of m random bits. Structure comes only from
  finite size: a short tape cannot contain all words of a given length
  equally often, so longer words stay predictable up to larger m than
  shorter ones. The authors call this an ad hoc device for introducing
  correlations in a controlled way.
- **Result 1.** The average hit rate falls with m and rises with n. For
  alpha above one half there are environment sizes in which small guessers
  have a negative balance and larger ones a positive balance. The mutual
  information between guesses and environment, and the entropy of the
  guesser's output, are computed and both rise with n.
- **Result 2, roaming.** A guesser is moved to a tape one bit longer after
  a run with positive balance and one bit shorter after a negative one.
  Each size n settles around its own break-even environment size. The
  authors say it is unclear why a guesser would seek a larger environment,
  and suggest crowding by simpler guessers as one reason.
- **Result 3, competition.** Guessers with n from 1 to 4 compete for 100
  slots at fixed m. A guesser replicates when its balance exceeds twice a
  metabolic load proportional to n, and dies when its balance is negative.
  Small guessers take over small environments, larger guessers larger
  ones; some coexistence is seen after 10 000 iterations, with no claim of
  convergence. The size n does not mutate in this experiment.
- **Result 4, exhausted resources (Figure 8).** A correctly guessed bit is
  unavailable for a time. This enters as a factor on the reward: with
  exhaustion efficiency beta, the average reward is reduced in proportion
  to the guesser's own hit rate divided by m. (The equation is garbled in
  the extracted text; from the sentence that introduces it I read it as
  reward = (1 - beta p/m) p r, with p the hit rate.) With beta = 1 and
  alpha of 0.575 or 0.59, 1- and 2-guessers survive only between a lower
  and an upper environment size: below the lower one they exhaust the
  tape, above the upper one they cannot predict it. Near the lower limit a
  move to a larger tape always pays.
- **Open questions the authors list.** Where environmental complexity comes
  from; co-evolution of guessers and environments, including whether any
  of it is open-ended; a guesser's output treated as another guesser's
  environment.

## What it leaves open

How a guesser acquires its string. Any dynamics of depletion: Figure 8 is a
mean-field correction for one guesser type at a time, with no competitors
on the depleted tape and no rule for sharing it. Mutation of n. Energy in
physical units. Whether anything generates new environments.

## What it means for us

Our reading:

- **What is prescribed and what arises.** Prescribed: the family of tasks
  (tapes indexed by m), the family of predictors (indexed by n), the
  optimal string for each pair, the cost and reward per bit, the roaming
  rule, and the depletion factor. Arises: which n has a positive balance
  at which m, and the segregation of sizes under competition. Agents,
  heredity and selection are assumed. Income is the prediction score
  itself, minus a cost per attempt.
- **Does exploitation generate further opportunities?** No. The larger
  environments exist from the start. Depletion removes the smallest
  environments from the viable range, and the prescribed roaming rule then
  carries a guesser toward larger ones, where its hit rate is lower. This
  is the pattern the archive calls loss avoidance (AP1, archive, proposed):
  exploitation raises the relative return to a larger memory by lowering
  what a small one can get.
- **The guide's check** asks which conclusions rest on the rule for sharing
  a depleted source. As far as the text goes, none can, because no sharing
  rule exists: Figure 8 has one guesser type per environment. By the
  formula as I read it, a better predictor still earns more at every
  m of 2 or more, and loses more to depletion in absolute terms (my
  arithmetic, not stated in the paper).
- It is the same structure as the legacy ladder (P01 to P03): a sequence
  arranged by hand, through which types sort. It adds a measured
  information quantity and a clean statement of when costly memory pays.
