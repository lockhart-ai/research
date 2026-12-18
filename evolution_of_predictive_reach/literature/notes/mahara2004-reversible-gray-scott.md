---
key: mahara2004-reversible-gray-scott
citation: Mahara H., Suematsu N. J., Yamaguchi T., Ohgane K., Nishiura Y., Shimomura M. "Three-variable reversible Gray-Scott model." J. Chem. Phys. 121 (18), 8968-8972 (2004).
link: https://doi.org/10.1063/1.1803531 (open copy in the Hokkaido University repository, https://eprints.lib.hokudai.ac.jp/dspace/handle/2115/5428)
type: peer-reviewed
read: full text of the repository PDF through a fetch tool's account, not the text itself. The tool reported that operators and subscripts were garbled in extraction, that it reconstructed the equations from context, and that figures were unreadable. Every number and equation below needs checking against the paper before reuse.
checked: 2026-12-17 (L002; new note)
bears_on: [thermodynamically consistent reaction-diffusion, Q1.3, I001, models]
---

## What it asks

Can the Gray-Scott model be made reversible, so that entropy production is
defined, while keeping self-replicating patterns? And does entropy
production explain why pulses replicate?

## What it shows and how

Source reports (as relayed by the tool):

- **Scheme.** Both steps are made reversible: substrate plus two
  autocatalyst molecules to three autocatalyst molecules, and autocatalyst
  to product, each with a backward step. The two backward rate constants
  are set equal. The product P becomes a third dynamical variable; it
  diffuses and is removed by the flow. The feed keeps the form of the
  original model: a flow that supplies substrate and washes out all three
  species at the same rate.
- **Equations (reconstructed by the tool).** Substrate: loss by the forward
  autocatalytic step, gain by its reverse, and the feed term. Autocatalyst:
  the opposite reaction terms, loss to product and by flow, gain from the
  reverse of the second step. Product: gain from autocatalyst, loss by the
  reverse step and by flow. Plus diffusion of all three.
- **Entropy production.** Reaction part: for each step, forward rate minus
  backward rate times the logarithm of their ratio. Diffusion part: for
  each species, diffusion coefficient times squared gradient over
  concentration. Both integrated over space. The washed-out state with
  substrate only is used as the state of zero entropy production.
- **Numerics.** One dimension, no-flux boundaries, 431 sites, backward rate
  constant 10^-3, feed 0.03, forward rate of the second step 0.06, with a
  slowly diffusing product.
- **Results.** Self-replicating pulses survive at this small backward rate
  and fill the domain. Entropy production rises in steps, one per
  replication, and levels off; about 0.023 per pulse in the final array of
  about ten pulses. A single isolated pulse has entropy production that
  depends on the room it has. The authors test and reject, for this
  system, the hypothesis (from earlier work on a reversible Brusselator)
  that a pulse replicates because that lowers or bounds its entropy
  production. As the backward rate goes to zero the phase diagram tends to
  the original model's; as it grows, the saddle-node structure collapses
  near a backward rate of 0.0093 and the Hopf line disappears.
- **Not treated, according to the tool's account.** Entropy flow across
  the boundary; whether the flow terms are thermodynamically consistent;
  two dimensions (mentioned as unpublished).

## What it leaves open

The entropy balance, which the same group gave later (note
`mahara2010-entropy-balance`). The thermodynamic status of the feed. Any
time-dependent feed.

## What it means for us

Our reading:

- This is the least costly route to defined entropy production in our
  working model: one extra variable and one small parameter, with the
  familiar spot and pulse phenomenology intact for backward rates around
  10^-3 and lost by about 10^-2. The window should be mapped in two
  dimensions before use; that was not published here.
- It is only half a fix. The zero-entropy-production state it uses is the
  empty, washed-out state, which is not the chemical equilibrium of the
  reversible reactions (in a closed vessel these would run almost entirely
  to product). The feed remains a flow term with no reservoir and no
  chemical potential, so the work done by the supply, which is what
  "capture of free energy" needs, is not defined. For that, see
  `falasco2018-turing-information` and `hao2025-variational-gray-scott`.
