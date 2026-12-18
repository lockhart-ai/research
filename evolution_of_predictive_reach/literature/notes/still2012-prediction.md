---
key: still2012-prediction
citation: Still S., Sivak D. A., Bell A. J., Crooks G. E. "Thermodynamics of prediction." Physical Review Letters 109, 120604 (2012).
link: https://doi.org/10.1103/PhysRevLett.109.120604
type: peer-reviewed
read: full text of the arXiv version, arXiv:1203.3271v3 (dated 5 October 2012, after journal publication), including footnote 24, which holds the derivation. The journal page was not opened, so the text was not compared with the printed version.
checked: 2026-12-17
bears_on: [Q1.2, Q1.3, K01, K04, K05, K06, K11, K12, P05]
---

## What it asks

For a system driven by a stochastic signal, how is the quality of the
implicit model the system holds of that signal related to how much of the
work done on it is lost?

## What it shows and how

Everything in this section is what the paper states, in our notation
(m_t = I[s_t; x_t], q_t = I[s_t; x_{t+1}]).

**Setting and assumptions.**

1. Discrete time. A system with state s_t and a signal x_t. The system's
   dynamics are a fixed Markov kernel p(s_t | s_{t-1}, x_t).
2. The signal is any stochastic process p(x_0, ..., x_tau). It need not be
   Markov or stationary, and the system need not know its statistics.
3. There is no feedback from the system to the signal. This is stated
   explicitly.
4. The system is in contact with one heat bath at inverse temperature beta
   throughout, and starts in equilibrium with x_0.
5. Each time step has two parts. In the work step the signal changes at
   fixed system state, and the work is the energy change
   E(s_t, x_{t+1}) - E(s_t, x_t). In the relaxation step the system state
   changes at fixed signal, exchanging heat.
6. Dissipation is defined as average work minus the change in
   nonequilibrium free energy, where that free energy is the functional
   <E> - kT H[s | x] of the conditional distribution p(s | x), averaged over
   the signal (Eqs. 8, 9, 11, 13).

**Results.**

| # | Statement | Kind | Holds over |
| --- | --- | --- | --- |
| R1 | beta <W_diss[x_t -> x_{t+1}]> = m_t - q_t (Eq. 14) | equality | one work step, averaged over system paths and signal realisations |
| R2 | beta <W_diss> = sum_t (m_t - q_t) - beta <Delta F_neq^relax> (Eq. 17) | equality | the whole protocol, t = 0 to tau |
| R3 | sum_t (m_t - q_t) <= beta <W_diss> <= beta <W_ex> (Eq. 18) | bound | the whole protocol. The first inequality uses <Delta F_neq^relax> <= 0 (relaxation moves toward equilibrium on average, Eq. 16). The second uses the equilibrium start (Eq. 10) |
| R4 | -beta <Q> >= I^e + sum_t (m_t - q_t), with I^e = H[s_0|x_0] - H[s_tau|x_tau] (Eq. 21) | bound | the whole protocol. An equality with the relaxation term added (Eq. 20) |

The derivation of R1 (footnote 24) is short: the work in a work step is an
energy difference at fixed s, so the energy terms cancel against those in
the free energy, leaving H[s_t | x_{t+1}] - H[s_t | x_t], which equals
m_t - q_t.

The paper's verbal conclusion is conditional: a system that is built to
keep memory of its environment has to be predictive to approach the least
possible dissipation. It names the matching inference problem as
maximising predictive power at a given level of memory, citing Still 2009.

## What it leaves open

The paper's own text leaves these untreated: any feedback from system to
signal; continuous time; what a system would do with work it does not
dissipate (there is no load or work output in the model); the cost of
building or maintaining the kernel; and whether the bound R3 is tight.

Others report on the last point. In steady-state two-state models the
share of total dissipation that is nostalgia lies between
1/(1 + k_env/k_sys) and 1, reaching 1 only when the system relaxes much
faster than the signal changes (Quenneville and Sivak 2018, see
`quenneville2018-nostalgia-dissipation.md`). Marzen and Crutchfield
(arXiv:1707.03962, read in part) state that no guarantee of tightness had
been given for the continuous-time rate.

## What it means for us

Our reading, not the paper's:

- **R1 is close to an identity.** It follows from the definitions for any
  conditional distribution p(s_t | x_t) and any kernel. Detailed balance
  and the equilibrium start are not used for R1; they enter only in R3 and
  R4. The physical content sits in the definition of dissipation as the
  loss of free energy that an agent conditioning on the signal value could
  still recover.
- **The work-step quantity is not heat.** No heat flows in a work step. In
  a stationary regime with free relaxation all the work absorbed is
  eventually dissipated as heat (stated by Quenneville and Sivak 2018), so
  the total loss per update is the whole work done by the signal, of which
  m - q is the part fixed by information alone.
- **No external experimenter is needed to run the system.** The
  "protocol" is the environment itself, and the system is free-running.
  Two idealisations remain: the signal is a work source that the system
  cannot affect, and "lost" is measured against a reference agent who
  knows the current signal value.
- **Sign.** m_t - q_t >= 0 is guaranteed by data processing when s_t is
  independent of x_{t+1} given x_t, which holds for a first-order Markov
  signal without feedback (K01's assumption). The paper allows any signal.
  For a signal with longer memory the term can be negative: a system that
  does not relax, with x_1 independent of x_0 and x_2 = x_0, has m_1 = 0
  and q_1 > 0. We did not find this discussed in the paper.
- **There is no work output.** A more predictive system at fixed memory is
  one that absorbs and dissipates less. Nothing in the paper turns that
  into captured free energy. This matches alert C1: holding a record of
  the drive can go with absorbing less from it.
- **The statement is conditional on memory.** With no memory, nostalgia is
  zero. The result gives no reason for memory to exist.

**Check of `log/known-results.md`.**

- K04 is accurate in substance. Three conditions are missing from its
  conditions column: no feedback from system to signal; the specific
  definition of dissipation (work minus the change in free energy
  conditional on the signal); and that the full-protocol statement is the
  equality R2, from which the bound follows. The values in the paper are
  time-dependent sums, which reduce to m - q per update only in a
  stationary regime.
- K05 follows from R1 and R2 when the relaxation term is held fixed, as
  K05's conditions say. "At fixed protocol" is loose: in the paper m and q
  are both set by the kernel and the signal statistics, so q can change at
  fixed m only if one of those changes. The paper has nothing on
  recoverability; the caveat in K05 is the manuscript's own and is
  consistent with the paper.
- K06 is arithmetic on R1 and is correct: along a path where each added
  nat of memory is fully predictive, m - q does not change. Later papers
  add to it; see `still2020-memory.md`.
