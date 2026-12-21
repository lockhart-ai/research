# Formal statement of the fundamental question

**Draft for review · Astra revision of the coordinating draft.** [Programme summary](TARGET.md) · [Governing question](FUNDAMENTAL-QUESTION.md)

The first conjecture asks whether a finite, thermodynamically consistent example exists. Section 4.1 defines that result, the set of admissible parameters and the subsequent dynamical questions. Sections 4.2 and 4.6 specify how to test the proposed mechanism. The stronger probability statements in §4.4 are extensions.

How to read it:

- **Citations.** A citation with no mark is to a paper whose full text was read directly, as recorded in the programme's note on it. Every other citation carries "(not read in full)": the paper was read in part, as an abstract, or through a tool's account of its text. `programme/formal-statement-sources.md` lists every work, its identifier, how it was read and what it supports here.
- **Ledger identifiers.** K01, KL07, P24, X17 and the like refer to `log/known-results.md`, `log/principles.md` and `log/dead-ends.md`. "Leaf 1.3" and similar refer to `programme/programme.md`.
- **Labels in section 4.** Every item is one of: **Definition**; **Known result** (with source and conditions); **Conjecture (ours)**; **Open choice** (a decision for the owner, listed in section 6).
- **"Unsure"** marks a point where this draft does not know, or where the literature has no settled definition. These are collected in Appendix A.

## How to read this

Read §0 for the governing question and original wording. Sections 4.1–4.2 give the proposed criteria. Section 6 records methodological choices. The 18 December remarks on inevitability are retained as historical context. The current criterion is physical feasibility.

Reading level, stated once: no paper's full text was read directly for
this draft. Unmarked citations rest on a note in `literature/notes/` that
records a full read. Every other citation carries "(not read in full)",
and equations taken through a fetch tool's summary were not checked
against the source's own text.

Added by the coordinating session on review, 19 December: the correction
to one row of the table under the cost constraint (a lemma since shown to
fail as stated), and section 3.6a. Changed after the independent review
of 21 December: the frontier in section 3.7 is now the population measure
used in `TARGET.md`. The five clauses of section 4.2 are named. Section 4.6 distinguishes the observable, the environmental requirement and the causal mechanism. The programme summary and this reference use the same finite existence test.

## 0. The owner's words

The passages below are copied from `programme/FUNDAMENTAL-QUESTION.md` without change.

**The first sentence of the fundamental question**

> Under what conditions does the dissipation of free energy give rise to the progressive accumulation of predictive information within localized physical structures?

**The central hypothesis**

> The accumulation of environmental predictive information may be understood as a recurrent thermodynamic process governed by a reciprocal relationship.
>
> The capacity to acquire and maintain predictive information is constrained by access to free energy.
>
> The capacity to access free energy is reciprocally constrained by predictive information.
>
> Where additional predictive information enables access to previously inaccessible free energy, and the resulting return exceeds the physical costs of acquiring, maintaining and exercising that capability, conditions exist for its persistence and further development.
>
> Under appropriate circumstances, these reciprocal constraints may give rise to an autocatalytic process in which increasing access to free energy supports increasingly capable representations of the environment, which in turn enable access to further free energy.

**The shortest formulation**

> If I were to distil the entire research programme down to a single question, it would be this.
>
> Is there a general thermodynamic mechanism by which a physical system, in the course of dissipating free energy, progressively develops parts that are capable of predicting increasingly extensive aspects of itself?
>
> And our proposed explanation is that the reciprocal dependence between access to free energy and the capacity to predict the environment can, under certain conditions, make the accumulation of predictive information a self-reinforcing physical process.

**The two clarifications of 18 December 2026**

> "The only thing I want to show is that in a driven kinetic thermodynamic system that supports encoding information about the environment in subsystems, there is a way to show that that environmental information quantity can increase naturally so if you play such a system forward you see rising quantities of encoded environmental information. Everything else follows as paths towards why that would be not just permitted by the second law, but inevitable in some way, when the surrounding environment supports it."

> "The transition from no memory to memory tackles the abiogenesis problem which maybe is difficult. I asked initially that we understand the limits around where that could or could not occur."

Those words govern. Nothing below replaces or rewords them. This file proposes one formal reading of them for the owner to accept, correct or reject, phrase by phrase. Where a phrase admits more than one formal reading, the alternatives are listed and the decision is left to the owner (section 6). Where the programme document and the owner's words differ, the owner's words are followed and the difference is recorded (Appendix B).

## 1. Notation

One table for the whole document. No symbol stands for two things. Where a source or a ledger entry uses a different symbol, the text says so at the point of use. A symbol marked "used only here" is local to the passage it appears in and is not in the table. Information is in nats inside formulas that contain $k_B T$, and in bits when a value is reported; one bit is $\ln 2$ nats.

| Symbol | Meaning | Units |
| --- | --- | --- |
| **General** | | |
| $t$ | Time, measured from the start of a history | s |
| $t_1$, $t_2$ | Start and end of a comparison window, fixed in advance | s |
| $k_B$ | Boltzmann's constant | J/K |
| $R$ | The gas constant. It appears only in the product $RT$, in formulas for reaction networks written per mole | J/(mol K) |
| $\nu$ | Label of a reservoir (a heat bath, or a heat bath that also supplies particles, called a chemostat) and of the transitions it mediates | none |
| $T_\nu$, $\mu_\nu$ | Temperature and chemical potential of reservoir $\nu$. With one temperature throughout, written $T$ | K; J per particle |
| $\mathcal{Z}$, $z$, $Z_t$ | State space of the whole system; one microstate; the random microstate at time $t$ | none |
| $\rho_t(z)$ | Probability that $Z_t = z$ | none |
| $w^{(\nu)}_{z'z}$ | Rate of the jump from $z$ to $z'$ mediated by reservoir $\nu$ | 1/s |
| $\epsilon_z$, $n_z$ | Energy of microstate $z$; number of particles of the exchanged species in $z$ | J; none |
| $\lambda_t$ | External protocol: any parameter of the energies or the reservoirs that is changed from outside the system | as declared |
| $\mathfrak{S}$ | A system specification (section 2.1) | none |
| $\theta$ | The parameters of a specification: supply, rates, energies, geometry | as declared |
| $\Theta_{\mathrm{phys}}$ | Family of physically admissible parameters at a specified size and resource budget (§4.1) | none |
| $\Theta_{\mathrm{rec}}(\rho_0)$ | Parameters admitting recurrent accumulation through the tested feedback from preparation $\rho_0$ (§4.1) | none |
| $\Theta_{\mathrm{suff}},\Theta_{\mathrm{nec}}$ | Inner and outer bounds on the feasible set for that preparation | none |
| $\omega$ | One history: one realisation of the whole system and its protocol over a run | none |
| $\Pr$, $\mathbb{E}$ | Probability and average over histories of one specification | none |
| **Thermodynamics** | | |
| $\bar{\epsilon}_t$ | Mean energy of the system | J |
| $\dot{Q}^{(\nu)}_t$ | Mean heat flow into the system from reservoir $\nu$ | W |
| $\dot{W}_{\mathrm{drive}}$ | Mean work rate done on the system by the protocol | W |
| $\dot{W}_{\mathrm{chem}}$ | Mean chemical work rate done on the system by the chemostats | W |
| $\dot{W}_{\mathrm{out}}$ | Mean work rate delivered by the system to a load | W |
| $\dot{\Sigma}_t$ | Mean total entropy production rate | W/K |
| $\Sigma_{[t_1,t_2]}$ | Total entropy production between $t_1$ and $t_2$ | J/K |
| $F^{\mathrm{eq}}$ | Equilibrium free energy | J |
| $\mathcal{F}$ | Nonequilibrium free energy | J |
| $W_{\mathrm{diss}}$ | Dissipated work | J |
| **Information** | | |
| $H[A]$, $H[A \mid B]$ | Shannon entropy of $A$; conditional entropy of $A$ given $B$ | nats or bits |
| $I[A;B]$, $I[A;B \mid C]$ | Mutual information between $A$ and $B$; the same given $C$ | nats or bits |
| $D[\rho \Vert \rho']$ | Relative entropy (Kullback-Leibler divergence) of $\rho$ from $\rho'$ | nats |
| $\mathbf{E}$ | Excess entropy of a stationary process: mutual information between its whole past and whole future | bits |
| $C_\mu$ | Statistical complexity of a stationary process: entropy of its causal states | bits |
| **Partition and observable** | | |
| $\mathcal{G}$ | The rule, fixed in advance, that identifies structures in a microstate | none |
| $u$, $\mathcal{U}_t$ | A unit (a reproducible kind of structure, section 3.4); the set of qualifying units at time $t$ | none |
| $S_t$, $S_t^u$ | State of a structure at time $t$. The summary writes $R_t^u$ for the present physical record, with the measured components of $S_t^u$ fixed in advance | none |
| $X_t$ | State of that structure's environment at time $t$: everything in $Z_t$ and $\lambda_t$ that is not $S_t$ | none |
| $M_t$ | State of the medium: the part of the system that belongs to no structure | none |
| $f$, $Y_{t+\tau}$ | The target map, fixed in advance; the target $Y_{t+\tau} = f\big(X_{[t+\tau,\, t+\tau+\tau_{\mathrm{win}}]}\big)$, "the future to be predicted" | none |
| $\tau$ | Lead: how far ahead of the present the target begins | s |
| $\tau_{\mathrm{win}}$ | Length of the future window the target covers | s |
| $\tau_{\mathrm{sus}}$ | Persistence window: how long a structure, or a level of capability, must last to count as sustained | s |
| $\tau_{\mathrm{relax}}$ | Time for the system with its structures held fixed to settle to its stationary statistics | s |
| $\tau_{\mathrm{ret}}$ | Retention time of a record at fixed environment | s |
| $I_{\mathrm{mem}}$ | Memory: $I[S_t; X_t]$. The ledgers write $m$ | bits |
| $I_{\mathrm{pred}}$ | Predictive information: $I[S_t; Y_{t+\tau}]$. The ledgers write $q$ for the case $Y = X_{t+1}$ in discrete time | bits |
| $I_{\mathrm{nonpred}}$ | Non-predictive remainder: $I_{\mathrm{mem}} - I_{\mathrm{pred}}$ | bits |
| $\dot{I}^{S}$, $\dot{I}^{X}$ | Information flow: rate of change of $I[S_t; X_t]$ caused by jumps of the structure, and by jumps of the environment | nats/s |
| $I_{\mathrm{typ}}(t)$ | Typical-unit statistic: median of $I_{\mathrm{pred}}$ over qualifying units | bits |
| $I_{\mathrm{front}}(W)$, $M_\omega(W)$ | Sustained population frontier in window $W$, with the history $\omega$ explicit in the second notation (§3.7) | bits |
| $\mathcal{I}(t)$ | Whichever of the two statistics has been declared | bits |
| $\delta$ | A margin fixed in advance, below which a difference is not counted | bits |
| **Hypothesis** | | |
| $J_{\mathrm{cap}}$ | Rate at which a structure captures free energy (section 3.8) | W |
| $P^{\ast}_t(I)$ | Access function: greatest capture rate attainable at time $t$ with at most $I$ of predictive information (leaf 1.1 writes $P^{\ast}(I)$) | W |
| $C(I)$ | Cost function: least power needed to acquire, hold and use $I$ of predictive information (leaf 1.3) | W |
| $C_{\mathrm{acq}}$, $C_{\mathrm{hold}}$, $C_{\mathrm{use}}$ | The parts of $C(I)$: acquiring, maintaining, exercising | W |
| $W_{\mathrm{build}}$ | One-off free energy needed to construct a more capable structure | J |
| $\operatorname{Net}_t(I)$ | Net return: $P^{\ast}_t(I) - C(I)$ | W |
| $\mathcal{F}_{\mathrm{res}}$ | Reserve: free energy a structure holds and can commit | J |
| $\eta$ | Fraction of the return that is reinvested in predictive capability (K09) | none |
| $\alpha$ | Return per nat of predictive information (K09) | W per nat |
| $\ell_{\mathrm{nat}}$ | Construction cost per nat (K09 writes $l$) | J per nat |
| $\gamma_{\mathrm{loss}}$ | Loss rate of predictive information (K09 writes $\lambda$) | 1/s |
| $I_{\mathrm{ceil}}$ | Ceiling on predictive information in K09 (K09 writes $Q$) | nats |
| $\mathcal{R}$ | Return number $\eta \alpha / (\ell_{\mathrm{nat}} \gamma_{\mathrm{loss}})$ (K09 writes $R$) | none |
| $r_u$ | Persistence rate of unit $u$: its net rate of increase in number | 1/s |
| **Reach and localisation** | | |
| $L$ | Extent: the number of declared targets a record forecasts to the stated accuracy by the stated deadline | count |
| $B$ | Bits retained to sustain those forecasts | bits |
| $L/B$ | Predictive reach | count per bit |
| $\beta_{\mathrm{IB}}$ | Trade-off parameter of the information bottleneck | none |
| $\Lambda_{\mathrm{loc}}$ | Localisation share (section 3.14) | none |
| $\phi(E_x)$, $I_{\mathrm{func}}$ | Fraction of configurations with degree of function at least $E_x$, where $E_x$ is the source's symbol for a degree of function $x$; functional information $-\log_2 \phi(E_x)$ (the source writes $F(E_x)$ and $I(E_x)$) | none; bits |

## 2. The setting

This section fixes a class of systems in which the question can be posed without reference to prediction. It is a proposal. The class is the standard one of stochastic thermodynamics; nothing in it is new.

### 2.1 The class of systems

**Definition (system specification).** A specification $\mathfrak{S}$ consists of the following and nothing else.

1. **State space.** A countable set $\mathcal{Z}$ of microstates. Examples: the number of molecules of each species in each cell of a lattice (a stochastic reaction-diffusion system); the configuration of a lattice of sites with a few states each.
2. **Dynamics.** $Z_t$ is a continuous-time Markov jump process. A jump from $z$ to $z'$ through reservoir $\nu$ occurs at rate $w^{(\nu)}_{z'z}(\lambda_t)$. The distribution obeys the master equation

$$\frac{d}{dt}\rho_t(z') = \sum_{\nu}\sum_{z}\Big[w^{(\nu)}_{z'z}\,\rho_t(z) - w^{(\nu)}_{zz'}\,\rho_t(z')\Big].$$

3. **Reservoirs.** Each $\nu$ is a heat bath at temperature $T_\nu$. If it also exchanges particles with the system it has a chemical potential $\mu_\nu$ and is called a chemostat.
4. **Local detailed balance.** Every jump has a reverse, and the ratio of their rates is fixed by the entropy the jump produces in its reservoir:

$$k_B \ln\frac{w^{(\nu)}_{z'z}}{w^{(\nu)}_{zz'}} = -\frac{1}{T_\nu}\Big[\epsilon_{z'} - \epsilon_z - \mu_\nu\,(n_{z'} - n_z)\Big].$$

5. **Protocol.** Optionally, parameters $\lambda_t$ of the energies or of the reservoirs change in time according to a stated law, which may be random. In the base setting the law of $\lambda_t$ does not depend on $Z_t$.
6. **Initial condition.** A distribution $\rho_0$ over $\mathcal{Z}$.

Sources: the master equation, the single-reservoir form of local detailed balance and the quantities of section 2.2 are in Van den Broeck and Esposito 2015 (not read in full), their equations 1 to 22. The trajectory-level first law and the three kinds of driving are in Seifert 2012 (not read in full). For chemical reaction networks described by rate equations, the corresponding condition is $k^{+}/k^{-} = \exp(-\Delta_r G^{\circ}/RT)$ for each reaction, where $k^{+}$ and $k^{-}$ are its forward and backward rate constants and $\Delta_r G^{\circ}$ its standard Gibbs free energy of reaction (symbols used only here), with species divided into internal ones and chemostatted ones (Rao and Esposito 2016 (not read in full), their equations 9, 10 and 50).

What the definition excludes. A model with irreversible steps is outside the class, because item 4 requires every jump to have a reverse. The programme's reaction-diffusion model M01 has irreversible reactions (`knowledge/Q0.1.md`). In such a model entropy production, free energy and cost are not defined, so the phrases "dissipation of free energy" and "the return exceeds the physical costs" cannot be evaluated there. This is choice 8 in section 6.

**Unsure.** Deterministic rate equations are the large-number limit of this class. In that limit a "probability distribution over states of a structure" is replaced by concentrations, and mutual information has to be defined differently (Penocchio, Avanzini and Esposito 2022 (not read in full) do so for well-mixed networks whose species carry two labels). This draft takes the stochastic description as the base setting and does not say how the observable of section 3.6 carries over to a deterministic model.

### 2.2 What "driven" means, what is random, and the thermodynamic quantities

**Definition (driven).** A specification is driven if at least one of the following holds.

- **Autonomous driving.** The reservoirs are mutually inconsistent: no distribution satisfies detailed balance for all of them at once. Equivalently, some closed cycle of jumps has a non-zero affinity. For a reaction network: a network is detailed-balanced exactly when all its emergent cycle affinities vanish (Rao and Esposito 2016 (not read in full)); a driven network is one that is not. With time-independent parameters such a system settles into a nonequilibrium steady state.
- **External driving.** The protocol $\lambda_t$ changes in time. The source of the change is outside the system and does work on it.

The owner's "energy sources" are the reservoirs and the protocol. "Flow of free energy through the environment" is the free energy that the reservoirs and the protocol supply and that the system degrades (section 3.1).

**What is random.** Three things, and no others: the thermal noise in the jumps; the initial microstate, drawn from $\rho_0$; and the protocol, if its law is random. A history $\omega$ is one realisation of all three over a run. Every average and every information quantity in this document is taken over the ensemble of histories of one specification, unless a different ensemble is stated.

**Definitions (thermodynamic quantities).** All are averages over histories.

| Quantity | Definition | Source |
| --- | --- | --- |
| Energy | $\bar{\epsilon}_t = \sum_z \epsilon_z(\lambda_t)\,\rho_t(z)$ | Van den Broeck and Esposito 2015 (not read in full), eq. 7 |
| Work by the protocol | $\dot{W}_{\mathrm{drive}} = \sum_z \rho_t(z)\,\frac{d}{dt}\epsilon_z(\lambda_t)$: energy change at fixed microstate | Same, eq. 12; trajectory form in Seifert 2012 (not read in full), eqs. 14 to 16 |
| Chemical work | $\dot{W}_{\mathrm{chem}} = \sum_\nu \mu_\nu \times$ (mean rate of particles entering from chemostat $\nu$) | Same, eq. 15, for one reservoir; Rao and Esposito 2016 (not read in full), eq. 69, for reaction networks |
| Heat | $\dot{Q}^{(\nu)}$: the energy, less the chemical work, carried into the system by jumps through $\nu$ | Van den Broeck and Esposito 2015 (not read in full), eq. 16 |
| First law | $\frac{d}{dt}\bar{\epsilon}_t = \sum_\nu \dot{Q}^{(\nu)} + \dot{W}_{\mathrm{drive}} + \dot{W}_{\mathrm{chem}} - \dot{W}_{\mathrm{out}}$. The last term is present only when the system delivers work to a load; the source's form has no load | Same, eqs. 10 and 11 |
| Entropy production rate | $\dot{\Sigma}_t = k_B \frac{d}{dt}H[\rho_t] - \sum_\nu \dot{Q}^{(\nu)}/T_\nu \ge 0$, with the explicit form below | Same, eqs. 17 to 21, for one reservoir; several reservoirs in Parrondo 2023 (not read in full), eq. 44 |
| Equilibrium | A stationary state with $\dot{\Sigma} = 0$: every jump is balanced by its reverse. It exists only if the specification is not driven | Van den Broeck and Esposito 2015 (not read in full), eq. 5 |
| Nonequilibrium steady state | A stationary state with $\dot{\Sigma} > 0$ | Seifert 2012 (not read in full), section 1.2 |
| Equilibrium free energy | $F^{\mathrm{eq}}(\lambda) = -k_B T \ln \sum_z e^{-\epsilon_z(\lambda)/k_B T}$, for one bath at temperature $T$ | Esposito and Van den Broeck 2011 (not read in full), eq. 8 |
| Nonequilibrium free energy | $\mathcal{F}[\rho;\lambda] = \bar{\epsilon} - k_B T\,H[\rho] = F^{\mathrm{eq}}(\lambda) + k_B T\,D[\rho \Vert \rho^{\mathrm{eq}}_\lambda]$ | Same, eqs. 6 and 11 |
| Second law with work | $T\,\dot{\Sigma}_t = \dot{W}_{\mathrm{drive}} - \frac{d}{dt}\mathcal{F} \ge 0$, for one bath and no particle exchange | Same, eq. 10 |
| Dissipated work | $W_{\mathrm{diss}} = W - \Delta\mathcal{F} = T\,\Sigma$ over an interval, same conditions | Same, eq. 10 |

The explicit form of the entropy production rate is

$$\dot{\Sigma}_t = \frac{k_B}{2}\sum_{\nu}\sum_{z,z'}\Big[w^{(\nu)}_{z'z}\rho_t(z) - w^{(\nu)}_{zz'}\rho_t(z')\Big]\ln\frac{w^{(\nu)}_{z'z}\,\rho_t(z)}{w^{(\nu)}_{zz'}\,\rho_t(z')} \;\ge\; 0.$$

For reaction networks under rate equations the corresponding statements are: entropy production $T\dot{\Sigma} = RT\sum_{\text{reactions}}(J^{+} - J^{-})\ln(J^{+}/J^{-})$, with $J^{\pm}$ the forward and backward reaction fluxes; and a nonequilibrium Gibbs free energy that exceeds its equilibrium value by $RT$ times a relative-entropy-like function of the concentrations (Rao and Esposito 2016 (not read in full), eqs. 55, 70 and 74).

**Unsure.** The sum over several reservoirs in the explicit formula is the usual extension of the single-reservoir formula. The part of Van den Broeck and Esposito 2015 (not read in full) that this draft's tool reached covers one reservoir. The master-equation section of Seifert 2012 (not read in full) was not reached. The formula should be checked against one of them before it is relied on.

**Definitions (information between parts).** Let the microstate split as $Z_t = (S_t, X_t)$.

- **Bipartite dynamics.** No jump changes $S$ and $X$ together (Horowitz and Esposito 2014 (not read in full), eq. 2).
- **Information flow.** Under bipartite dynamics, $\frac{d}{dt}I[S_t;X_t] = \dot{I}^{S} + \dot{I}^{X}$, where $\dot{I}^{S}$ collects the changes caused by jumps of $S$ and $\dot{I}^{X}$ those caused by jumps of $X$. $\dot{I}^{S} > 0$ means that the structure's own jumps are building correlation with the environment: it is "learning about or measuring" it. $\dot{I}^{S} < 0$ means its jumps are consuming or erasing correlation (same source, eqs. 9 and 10, in its notation $X$, $Y$).
- **Second law for a part.** $\dot{\Sigma}^{S} = k_B\frac{d}{dt}H[S_t] - \sum_{\nu \text{ acting on } S}\dot{Q}^{(\nu)}/T_\nu - k_B\,\dot{I}^{S} \ge 0$, and likewise for $X$. Without the information-flow term the balance of one part has no guaranteed sign (same source, eqs. 11 and 12; for discrete-time dynamics with feedback, Crooks and Still 2019).
- **Free energy of correlation.** For two parts with additive energies, $\mathcal{F}(S,X) = \mathcal{F}(S) + \mathcal{F}(X) + k_B T\,I[S;X]$ (Parrondo 2023 (not read in full), eq. 39).
- **Transfer entropy** is a different quantity: the information that the past of one process adds about the next step of another, beyond that process's own past (Schreiber 2000 (not read in full)). It is directed and is defined on trajectories.

### 2.3 The partition into structure and environment

**Definition (identification rule).** A rule $\mathcal{G}$, fixed before any measurement, takes a microstate (or a short stretch of history) and returns the structures present, each with a state $S_t$ built from the degrees of freedom the rule assigns to it. The environment of a structure is everything else: $X_t$ consists of all of $Z_t$ outside the structure, including other structures and the medium, together with the protocol $\lambda_t$.

Three consequences follow from the owner's words and are stated here because they separate this setting from the one most of the literature uses.

- The environment of a structure is mostly **inside the same physical system**. The shortest formulation says "predicting increasingly extensive aspects of itself": the parts predict the system they are parts of. So the environment generally responds to the structure. Feedback from structure to environment is the normal case, not an exception. (Choice 4 in section 6.)
- Structures **form, persist and disappear** ("various structures form, persist and disappear"). The set of structures is not fixed, the degrees of freedom belonging to one structure can change, and material can pass through a structure. Bipartite dynamics then fails in general, and the information flow and the second law for a part, as defined above, are not available without further work. Leighton, Ehrich and Sivak 2024 (not read in full) give a version that needs only that each jump can be assigned to one of two baths.
- Mutual information is a property of a joint distribution. **One structure in one history has no mutual information with anything.** The quantity is defined for a unit: a kind of structure that recurs across histories, or many times within one history under stationarity (section 3.4).

### 2.4 What Still et al. 2012 assume, and what the question needs relaxed

The assumptions are as recorded in the programme's note `still2012-prediction.md`, which is a reading of the full text.

| # | Assumption in Still, Sivak, Bell and Crooks 2012 | Needed by the owner's question? | Reason |
| --- | --- | --- | --- |
| 1 | Discrete time. The system's dynamics are a fixed Markov kernel $p(s_t \mid s_{t-1}, x_t)$ | **Relax "fixed".** | Accumulation means the structure, and so its kernel, changes over the run. A fixed kernel driven by a stationary signal settles to fixed values of $I_{\mathrm{mem}}$ and $I_{\mathrm{pred}}$ |
| 2 | The signal is any stochastic process; it need not be Markov or stationary | Keep | The result holds for any signal |
| 3 | No feedback from the system to the signal | **Relax.** | The hypothesis says exploitation changes the environment ("The exploitation of an environment changes its physical and informational structure"), and the parts predict "aspects of itself". With feedback, the sign argument behind the bound fails and the information flow can have either sign (`ehrich2023-autonomous-flows.md`; Crooks and Still 2019) |
| 4 | One heat bath at one temperature; the system starts in equilibrium with the first signal value | **Relax.** | A driven system need not start in equilibrium. At one temperature with one source, information returns at most what it costs (KL01); a return needs a fuel and a load, or two temperatures (KL01, KL07) |
| 5 | Each step is a work step (signal changes at fixed system state) then a relaxation step (system changes at fixed signal). The signal is a work source the system cannot affect | **Relax.** | In an autonomous system nothing separates the two steps, and the "signal" is other matter that obeys local detailed balance and is acted on in return |
| 6 | Dissipation is work minus the change in a nonequilibrium free energy defined from $p(s \mid x)$: the loss as judged by an agent who knows the current signal value | Keep as a definition, with its scope stated | It is a definition of what counts as lost. It is not total entropy production and it is not heat (section 3.1) |
| 7 | There is no load: nothing is done with work that is not dissipated | **Relax.** | The hypothesis needs a return. The paper has none |
| 8 | One system, given in advance | **Relax.** | Structures form and disappear (section 2.3) |

What survives all eight relaxations: the definitions of memory and predictive information as mutual informations between a system's present state and its environment's present and future. The equality $W_{\mathrm{diss}}/k_B T = I_{\mathrm{mem}} - I_{\mathrm{pred}}$ for one work step is close to an identity given assumption 6 (the note's reading), and holds for any kernel; its use as a bound on a whole run needs assumptions 3 to 5 (K04, KL06).

## 3. Definitions of the terms in the owner's statement

One subsection per phrase. Each gives: (a) a plain-language definition; (b) a mathematical definition; (c) the established term and its source; (d) what it is commonly confused with; (e) the alternative formalisations, what each commits the programme to, and a recommendation. A recommendation is a proposal. Where the choice matters it appears again in section 6.

### 3.1 "dissipation of free energy"

**(a) Plain language.** Free energy supplied to the system by its sources is degraded for good. It ends as entropy in the reservoirs. It is neither stored in the system nor passed on to a load.

**(b) Mathematics.** The dissipation rate is $T\,\dot{\Sigma}_t$ (watts), where $\dot{\Sigma}_t$ is the mean total entropy production rate of section 2.2, summed over everything inside a declared boundary. With more than one temperature, report $\dot{\Sigma}_t$ itself (W/K). Over an interval it is $T\,\Sigma_{[t_1,t_2]}$ (joules). The average is over histories. At a steady state at one temperature the first and second laws together give

$$T\,\dot{\Sigma} = \dot{W}_{\mathrm{drive}} + \dot{W}_{\mathrm{chem}} - \dot{W}_{\mathrm{out}},$$

that is, dissipation equals free energy supplied less work delivered to a load. (This line is our own two-step consequence of the definitions in section 2.2.)

**(c) Literature term.** Entropy production (rate); for one bath, dissipated work $W - \Delta\mathcal{F}$. Sources: Van den Broeck and Esposito 2015 (not read in full); Seifert 2012 (not read in full); Esposito and Van den Broeck 2011 (not read in full); for reaction networks, Rao and Esposito 2016 (not read in full).

**(d) Commonly confused with.**

- **Heat.** Heat is energy exchanged with a bath, and it can be exchanged reversibly. Only entropy production measures irreversibility. In the work step of Still et al. 2012 no heat flows at all, yet work is dissipated in their sense.
- **Dissipated work in Still et al. 2012.** Theirs is work minus the change of a free energy conditional on the signal value. For one work step it equals $k_B T\,(I_{\mathrm{mem}} - I_{\mathrm{pred}})$. It is one part of total dissipation: in steady-state two-state models the share lies between $1/(1 + k_{\mathrm{env}}/k_{\mathrm{sys}})$ and 1, where $k_{\mathrm{env}}$ and $k_{\mathrm{sys}}$ are the switching rate of the environment and the equilibration rate of the system (Quenneville and Sivak 2018 (not read in full)).
- **Free-energy supply, or throughput.** $\dot{W}_{\mathrm{drive}} + \dot{W}_{\mathrm{chem}}$ is what the sources put in. It equals the dissipation only at a steady state with no load and no storage.
- **Free energy captured by a structure** (section 3.8). Capture by a part is a transfer inside the boundary.
- **Entropy of the system**, $H[\rho_t]$, which can fall while entropy production is positive.
- **Maximum entropy production.** No such principle is assumed (section 4.5).

**(e) Alternatives.**

| | Formalisation | Commits the programme to |
| --- | --- | --- |
| A | Total entropy production inside a declared boundary | Models with thermodynamically consistent rates (section 2.1, item 4) and a stated boundary. With an open boundary, information gained and dissipation inside the boundary can be unrelated (Takahashi and Hayashi 2026, their Proposition 1) |
| B | Entropy production attributed to one structure, $T\,\dot{\Sigma}^{S}$, with the information-flow term | A bipartite partition. Not available for structures that exchange material with their surroundings |
| C | Free-energy throughput: the supply rate | Supply accounting only. It is not dissipation |

Recommendation: A for the phrase in the fundamental question, with C reported beside it, and B where the partition allows. In the owner's sentence dissipation is the circumstance ("in the course of dissipating free energy"). No formal statement below requires dissipation to rise or to be extremal.

### 3.2 "driven kinetic thermodynamic system"

**(a) Plain language.** An open physical system held away from equilibrium by sources of free energy, whose behaviour is given by the rates of its elementary processes, with those rates consistent with thermodynamics.

**(b) Mathematics.** A specification $\mathfrak{S}$ in the class of section 2.1 that is driven in the sense of section 2.2. "Thermodynamic" is read as local detailed balance (item 4). "Kinetic" is read as: the system is specified by transition rates, and what happens in the time available is decided by those rates and not by which state has the lowest free energy. "Driven" is read as: no equilibrium state exists, or the protocol varies.

**(c) Literature term.** Open (driven) nonequilibrium system; nonequilibrium steady state; non-detailed-balanced open chemical reaction network. Sources as in section 2. The programme's terms table says "driven nonequilibrium system".

**(d) Commonly confused with.**

- **Dynamic kinetic stability.** In origin-of-life chemistry, "kinetic" names the stability of a population of replicators whose members turn over while formation balances decay, a stability set by rate constants and not by thermodynamic state functions (Wagner and Pross 2011 (not read in full)). That is a property of replicating populations. The setting here does not assume replication.
- **Dissipative structure**, which is a pattern maintained by a flow. It is one kind of thing a driven system can contain, not the system.
- **A thermodynamic system at or near equilibrium.** The class here has no equilibrium state.
- **A system under an experimenter's protocol.** Much of the theory of information engines assumes an outside agent who applies a protocol. An autonomous system has none: one part acts on another, and is acted on in return (`ehrich2023-autonomous-flows.md`).

**(e) Alternatives.**

| | Reading | Commits the programme to |
| --- | --- | --- |
| A | Autonomous driving only: fixed, mutually inconsistent reservoirs | Everything a structure can predict is inside the system. An ideal reservoir at fixed temperature and chemical potential has nothing to predict (section 3.5) |
| B | External driving allowed: a supply that varies in time by a stated law | An environment with structure "to be known" can be put in directly, as a property of the energy source. The law of the supply must make no reference to prediction |
| C | "Kinetic" in the sense of dynamic kinetic stability | Replicating populations as part of the setting. This supplies copying, which the scope rule of leaf 0.2 lists as a separate capacity |

Recommendation: A and B both admitted, each model stating which it uses; not C. **Unsure:** what the owner intends by "kinetic". Reading (b) is this draft's guess. It is choice 13 in section 6.

### 3.3 "supports encoding information about the environment in subsystems"

**(a) Plain language.** The system has parts whose physical state can be set by what is around them and can then stay put long enough to matter. That is a capacity. It says the parts can hold a record. It does not say what the record will be about.

**(b) Mathematics.** Under a rule $\mathcal{G}$, a unit supports encoding if its state $S_t$ meets three conditions.

1. **States.** It has at least two distinguishable states. The capacity is at most $\log_2$ of the number of states, in bits.
2. **Retention.** At fixed environment its state persists: $I[S_t; S_{t+\tau_{\mathrm{ret}}}] > 0$ for a retention time $\tau_{\mathrm{ret}}$ no shorter than the lead $\tau$ of the forecast in question.
3. **Coupling.** Its transition rates depend on the environment's state, so that some history of the environment leaves $I[S_t; X_{t'}] > 0$ for an earlier or equal time $t' \le t$.

The amount actually encoded at time $t$ is the memory $I_{\mathrm{mem}}(t) = I[S_t; X_t]$, or more generally $I[S_t; X_{[0,t]}]$ about the environment's past. Averages are over histories. Units: bits.

**(c) Literature term.** Memory, in the sense of Still et al. 2012 (mutual information between a system's state and the signal that drives it). Condition 2 is "heritable information", the mutual information between a state now and the state a lag earlier (Tzelios and Bishop 2021 (not read in full)). The programme's terms table says "supports encoding: the system's parts have physical states that can hold a record".

**(d) Commonly confused with.**

- **Capacity and content.** The number of states bounds what can be held. It is not what is held. Counting capacity as information failed three times in earlier work (X17).
- **Entropy of the record and information in it.** A uniformly distributed two-state record has the same entropy whether it copies an outside bit or ignores it (programme, section 5).
- **Memory and predictive information.** Memory is about the environment's present and past; predictive information is about its future (section 3.6).
- **Holding and copying.** Holding a record is one capacity. Copying it, varying it and selecting among copies are three more, each declared separately (leaf 0.2). "Encoding" does not imply a code, a decoder or heredity.

**(e) Alternatives.**

| | Reading | Commits the programme to |
| --- | --- | --- |
| A | The capacity to hold a record is supplied in the specification, and declared | The claim starts from parts that can encode. This is the owner's first clarification and the programme's starting point |
| B | The capacity arises from the dynamics | Locating where record-holding can first appear. The owner's second clarification places this at the boundary of the question, to be located and not solved first |

Recommendation: A as the starting point, with B pursued as a limit (section 3.18). Whether copying may also be supplied is choice 10 in section 6.

### 3.4 "localized physical structures" (also "subsystems", "parts")

**(a) Plain language.** A part of the system that occupies a bounded region or a bounded set of degrees of freedom, stays recognisably the same for much longer than the microscopic processes take, and is picked out by a rule decided before anything is measured.

**(b) Mathematics.** The identification rule $\mathcal{G}$ of section 2.3 returns, for each time $t$, the structures present and the state $S_t$ of each. A structure qualifies at time $t$ if it has existed continuously for at least $\tau_{\mathrm{sus}}$, with $\tau_{\mathrm{sus}} \gg \tau_{\mathrm{relax}}$. A **unit** $u$ is a kind of structure, defined by $\mathcal{G}$, that recurs: across histories, or many times within one history when the statistics are stationary. Information quantities are defined per unit, over the ensemble of occurrences of that unit. $\mathcal{U}_t$ is the set of units with qualifying occurrences at time $t$.

**(c) Literature term.** No single settled term. Candidates: a subsystem of a bipartite process (Horowitz and Esposito 2014 (not read in full)), which assumes the partition is given; an "individual", defined as an aggregate that propagates information from its past to its future, with measures such as $I[S_{t+1}; S_t]$ and $I[S_{t+1}; S_t \mid X_t]$ (Krakauer et al. 2020 (not read in full), in whose notation the environment is $E$); a Markov blanket, which the programme lists as one option and which `literature/map.md` records as disputed. The programme's terms table says "a persistent part identified by a rule fixed in advance".

**(d) Commonly confused with.**

- **A fixed subsystem.** Stochastic thermodynamics usually takes a subsystem to be a fixed set of degrees of freedom. A self-organised structure is a pattern whose material can turn over and whose extent can change.
- **A spatially localised pattern and localised information.** That a structure is compact does not mean it holds more information than the medium around it (section 3.14).
- **One structure and a unit.** Statements about information are about units (section 2.3).

**(e) Alternatives.**

| | Rule | Commits the programme to |
| --- | --- | --- |
| A | A fixed partition: compartments or components named in the specification | The simplest measurement, and information flows are defined. Structures do not form or disappear, which the owner's statement describes them doing |
| B | A rule on the pattern, fixed in advance (for example a threshold on a field, with tracking) | Matches "various structures form, persist and disappear". Information flow between structure and environment is not defined in general. The result can depend on the rule, so at least two rules should be compared |
| C | A partition chosen by maximising an information measure of individuality | Krakauer et al. 2020 (not read in full) discuss this approach. Choosing the boundary on the same histories used to measure a rise introduces selection bias. Fix the rule before evaluation (leaf 0.1). |

Recommendation: B, with A as the first and simplest case, and the individuality measures of C reported as a check and not used to choose. **Unsure:** how to define a "unit" for self-organised structures so that it recurs often enough to estimate a distribution and is not chosen with the answer in view. The programme says "a type of structure tested over repeated histories". This draft has nothing sharper. Choice 5 in section 6.

### 3.5 "the environment" (also "surroundings", "the world around them", "aspects of itself")

**(a) Plain language.** For a given structure, everything that is not that structure and that it interacts with: the outside supply, the medium, other structures, and whatever it and others have left behind.

**(b) Mathematics.** $X_t$, as in section 2.3. It splits into an exogenous part, whose law does not depend on the structure (the protocol $\lambda_t$ and the reservoir parameters), and an endogenous part, which the structure can affect (the rest of the system).

**(c) Literature term.** "Signal" or "environment" in Still et al. 2012, where it is exogenous by assumption. "Environment" in Krakauer et al. 2020 (not read in full), where it is a second process whose update depends on the system's state. "Environmental record" in the programme's terms table, for lasting changes a structure makes.

**(d) Commonly confused with.**

- **A reservoir.** An ideal reservoir is unchanging and has no memory. Beyond its fixed temperature and chemical potential there is nothing in it to predict. Structure "to be known" has to be in a time-varying supply, or in the extended system itself.
- **The thermodynamic surroundings**, meaning the heat bath. The environment here is mostly other matter in the same system.

**(e) Alternatives.**

| | Reading | Commits the programme to |
| --- | --- | --- |
| A | Exogenous part only | Still's setting. The ceilings K01 and K02 apply. Exploitation cannot change what there is to predict, so the process cannot "contribute to producing" its own opportunity |
| B | Everything outside the structure | The owner's words ("aspects of itself"; "the exploitation of an environment changes its physical and informational structure"). The ceilings of K01 no longer hold. A structure's information about the part it has altered includes information about its own imprint, which has no value by itself (P20) |
| C | B, with the exogenous and endogenous parts reported separately | As B, at the cost of two numbers |

Recommendation: C. Choice 4 in section 6.

### 3.6 "predictive information"

**(a) Plain language.** How much knowing the present state of a structure reduces uncertainty about what its environment will do later. Zero means the structure's state tells nothing about what comes next. It is a statement about a statistical relationship, and says nothing yet about whether the structure uses it.

**(b) Mathematics.** For a unit $u$, a lead $\tau \ge 0$ and a target map $f$, all fixed in advance,

$$I^{u}_{\mathrm{pred}}(t) = I\big[S^{u}_t;\,Y^{u}_{t+\tau}\big] = \sum_{s,y}\Pr(s,y)\,\log_2\frac{\Pr(s,y)}{\Pr(s)\,\Pr(y)}, \qquad Y^{u}_{t+\tau} = f\big(X^{u}_{[t+\tau,\,t+\tau+\tau_{\mathrm{win}}]}\big).$$

$\Pr(s,y)$ is the joint probability, over occurrences of unit $u$ at time $t$, that the structure is in state $s$ and its target takes the value $y$. Units: bits. It lies between 0 and the smaller of $H[S_t]$ and $H[Y_{t+\tau}]$. The special case of Still et al. 2012 is discrete time with $Y = X_{t+1}$; the ledgers call that $q$.

Three bounds, with their conditions.

- With no feedback to the environment and a first-order Markov environment, $I_{\mathrm{pred}} \le \min\big(I_{\mathrm{mem}},\, I[X_t; X_{t+1}]\big)$, and a longer future window adds nothing (K01, K02).
- With no feedback and a stationary environment, $I[S_t; X_{(t,\infty)}] \le \mathbf{E}$, the environment's excess entropy. (Our one-line consequence of the data-processing inequality: the structure's state is built from the environment's past and from noise independent of its future.)
- With feedback, the structure can exceed the first bound by at most the information its own state carries about the next value that the present environment does not (P20).

**(c) Literature term.** Predictive information, in the sense of Still et al. 2012: mutual information between a system's present state and the future of the signal that drives it; the note on that paper records the names "memory" and "predictive power" for the two quantities, and later papers call the difference "nostalgia" (`ehrich2023-autonomous-flows.md`, `quenneville2018-nostalgia-dissipation.md`). The same words name a different quantity in Bialek, Nemenman and Tishby 2001 (not read in full): there both sides are the past and the future of one time series.

**(d) Commonly confused with.**

| Quantity | Definition | How it differs |
| --- | --- | --- |
| Memory | $I_{\mathrm{mem}} = I[S_t; X_t]$ (Still et al. 2012) | About the environment's present. Predictive information is the part of it that bears on the future. A record can hold much memory and little predictive information |
| Predictive information of a series; excess entropy | $\mathbf{E} = I[\text{past};\text{future}]$ of one stationary process (Bialek, Nemenman and Tishby 2001 (not read in full); Crutchfield and Feldman 2003 (not read in full), eq. 53) | A property of the environment alone: how much there is to know. It bounds what a structure can hold; it is not what a structure holds |
| Statistical complexity | $C_\mu$: the entropy of the causal states, the least memory that predicts as well as the whole past; $\mathbf{E} \le C_\mu$ (Shalizi and Crutchfield 2001 (not read in full)) | What optimal prediction of one process requires to be stored. A requirement on the cost side |
| Semantic information | The part of the system-environment information that is causally necessary for the system to stay viable, found by scrambling interventions (Kolchinsky and Wolpert 2018 (not read in full)) | Defined by its consequences. Predictive information is defined with no reference to use. A thermal switch holds predictive information about its drive before it has any use (K29) |
| Functional information | $I_{\mathrm{func}} = -\log_2 \phi(E_x)$, where $\phi(E_x)$ is the fraction of all configurations whose degree of function is at least $E_x$ (Hazen et al. 2007 (not read in full); Wong et al. 2023 (not read in full)) | A rarity of configurations relative to a stated function. No environment variable enters. It is not a mutual information. Some authors use the same words for semantic information (`kolchinsky2018-semantic.md`, `pinero2026-information-production.md`) |
| Information about a latent parameter | $I[S; \Theta]$ for a fixed hidden variable $\Theta$ of the environment; newly acquired information $I[S_{\mathrm{after}}; \Theta \mid S_{\mathrm{before}}]$ (Takahashi and Hayashi 2026, who write $W$ and $Z$) | The target is a fixed fact, not a future. The two agree when the future depends on the past only through $\Theta$ |
| "Instantaneous predictive information" | $I[Y_t; X_t]$ in the source's notation, where $Y_t$ is an internal (epigenetic) state that lags the environment $X_t$ by half a time step (Marzen and Crutchfield 2018 (not read in full)) | The same kind of quantity as here under a different timing convention; their $Y_t$ is not this document's target. Their result: the gain in a population's greatest growth rate from memory equals this quantity, under stated conditions and with the environment unaffected by the population |
| Learning rate; information flow; transfer entropy | Rates at which correlation is built or passed (section 2.2) | Rates, not amounts held. A sensor can have a high learning rate and hold little information (Brittain, Jones and Ouldridge 2017 (not read in full)) |
| Capacity; entropy of the record | Section 3.3 | Bounds, not content |

**(e) Alternatives.**

| | Formalisation | Commits the programme to |
| --- | --- | --- |
| A | State-to-future mutual information, as in (b) | A declared target and lead for every result. This is the programme's current definition |
| B | Information about a latent variable of the environment, in increments | A declared latent variable in place of a declared future. Increments are non-negative by construction, which suits "accumulation". The link to forecasting has to be shown case by case |
| C | Only the part that is used (semantic information) | An intervention for every measurement. Observation and use can then not fail separately, which the programme wants them to be able to do |
| D | Memory, $I[S_t; X_t]$: "encoded environmental information" without the restriction to the future | A weaker claim. The owner's first clarification uses these words; the fundamental question says "predictive" |

Recommendation: A as the observable, with D reported beside it always (the difference is Still's non-predictive remainder), B as a secondary report where a latent variable is natural, and C kept as the separate test of use (section 3.10). **Unsure:** whether the owner's "encoded environmental information" (first clarification) and "predictive information" (fundamental question) are meant as the same quantity. Choice 3 in section 6. The lead $\tau$ and the target map $f$ have no canonical choice; the programme requires that they be justified by physical timescales independently of their consequences for prediction (leaf 0.2).

### 3.6a Three quantities that are easily run together

Added on review, from the independent reviewer's derivation
(`theory/retained-information.md`, pull request 4; pending merge).

Let $S_t$ be a structure's present state, $S_{t'}$ an earlier state of the
same structure, $B_t = b(S_t)$ what the structure does (its action or
preparation), and $Y$ the declared future.

| Quantity | Formula | What it answers |
| --- | --- | --- |
| Held in the present state | $I[S_t; Y]$ | What can be predicted from the structure as it stands. This is the observable of section 3.6 and the only one that counts as held by the structure |
| Available to an observer who also kept an earlier reading | $I[S_t, S_{t'}; Y]$ | What watching the structure over time reveals. It can be positive when $I[S_t;Y]$ and $I[S_{t'};Y]$ are both zero. The chain rule gives $I[S_t;Y]-I[S_{t'};Y] = I[S_t;Y\mid S_{t'}] - I[S_{t'};Y\mid S_t]$, so a conditional increment is not a gain in what is held |
| Carried by the action | $I[B_t; Y]$ | What the structure's behaviour reveals. $I[S_t;Y] = I[B_t;Y] + I[S_t;Y\mid B_t]$: what is held splits into what the current action carries and what is absent from the current action |

The accumulation event in §4.1 concerns the first quantity. A gain confined to the observer's extra reading cannot establish a gain within the structure. The third quantity measures what the current action carries. Information absent from that action could affect a later one. The feedback claim requires a separate causal test.

Status: the identities are exact. Whether the programme adopts this
three-way report is for the owner (choice 7) and the review of pull
request 4.

### 3.7 "progressive accumulation", the typical unit and the frontier

**(a) Plain language.** As the system runs, the predictive information held by persistent structures goes up and stays up, and goes on doing so, by more than the controls show. It is reported two ways: for the typical structure, and for the best capability that is being sustained. The second is the frontier.

**(b) Mathematics.** Three definitions.

- **Typical unit.** $I_{\mathrm{typ}}(t)$ is the median of $I^{u}_{\mathrm{pred}}(t)$ over $u \in \mathcal{U}_t$, each unit weighted by its number of structures.
- **Frontier, the greatest sustained capability.**

The frontier describes a population in a particular history $\omega$. At each census let $q_{0.01}(t,\omega)$ be the highest threshold met or exceeded by at least 1% of eligible structures. With $W$ a window of scheduled censuses,

$$M_\omega(W)=I_{\mathrm{front}}(W)=\min_{t\in W} q_{0.01}(t,\omega).$$

It is the level the population has sustained throughout the window, whichever structures held it. It can rise, fall or vanish. It is not the record high over all history, which cannot fall (leaf 4.1).

The first draft took instead the best single unit's own minimum, $\max_{u}\min_{t'} I^{u}_{\mathrm{pred}}(t')$. That is kept under the name **continuity of a unit**, for questions about one structure persisting, and is not the frontier. The reviewer's example shows the difference: if two structures among a hundred take turns holding one bit and the rest hold none, the population sustains one bit, while the best single unit's minimum is zero.

- **Advance.** Score $\Delta_j M=M_\omega(W_j)-M_\omega(W_{j-1})$ against a declared margin $\delta>0$ after fixed-reader relaxation. Report the raw gain and excess over controls separately (§4.1).
- **Progression.** Require at least two successive advances in the same history. Evidence that one promoted another is a separate causal claim (§3.11).

**(c) Literature term.** None is settled for predictive information held by physical structures. Neighbouring terms: open-ended evolution, defined formally by Corominas-Murtra, Seoane and Solé 2018 (not read in full) for the complexity of a system's own state; passive and driven evolutionary trends (McShea 1994 (not read in full)). The programme's terms table defines progressive accumulation as a rise in a statistic declared in advance, beyond the controls.

**(d) Commonly confused with.**

- **Relaxation to a ceiling.** A fixed structure in a stationary environment gains information until it reaches the bound of K01 and stops. That is acquisition, not accumulation.
- **A rise in capacity.** More states is not more information (X17).
- **A rise because the environment became more predictable.** An unchanged reader then scores higher. The programme reports a native curve and a common-task curve to separate the two (section 4.1; K22, X10).
- **A rising record.** See the frontier above.
- **A rising mean under selection.** Selection can raise a mean, and even accelerate it, without any structure gaining information (K07, K08).
- **Growth of the system's own complexity.** A system's state can grow in entropy without bound while losing all information about any fixed earlier stage (`corominas2018-zipf-oee.md`). Accumulation here is of information about the environment.

**(e) Alternatives.** Two independent choices.

The statistic:

| | Statistic | Commits the programme to |
| --- | --- | --- |
| A | Typical unit | A claim about most structures. "Meanwhile, simpler forms of organization continue to thrive" suggests the typical unit may not rise |
| B | Frontier | A claim about the best. Needs the neutral null, because a maximum rises under variation alone (P24) |
| C | Both, side by side | Two curves. This is the programme's current rule |

What "progressive" requires:

| | Reading | Commits the programme to |
| --- | --- | --- |
| P1 | One rise beyond the controls, after relaxation | The weakest claim. A single step would satisfy it |
| P2 | At least two successive advances of $\delta$ or more, each sustained over a declared window of at least $\tau_{\mathrm{sus}}$, with no steps assigned by hand | A finite demonstration. Several gains may occur below one ceiling. |
| P3 | No ceiling: $\mathcal{I}$ grows without bound as the system and the time available grow | A theorem or a scaling law. No finite simulation shows it. By K01 it needs an environment whose own predictable structure is unbounded |

Use C and P2 for the finite test. Estimate the score of each type over comparable histories, then identify the frontier and median in each actual population. P3 is a separate scaling question.

### 3.8 "access to previously inaccessible free energy"

**(a) Plain language.** There is free energy in the environment that a structure cannot capture unless what it does depends on what the environment is going to do. With the information it can capture it; without, it cannot.

**(b) Mathematics.** Two definitions.

- **Capture.** $J_{\mathrm{cap}}$ is the mean rate at which a structure takes up free energy. In an isothermal, chemically driven system it means one of two things (decision D015, from KL07), and each model says which: (i) the power the structure passes from a driving reservoir to a driven process, $\dot{W}_{\mathrm{out}}$; or (ii) the free-energy flow that keeps the structure's own state away from equilibrium. It does not mean that the whole delivers more than it takes in.
- **Access function.** Fix a class of structures with the same means of sensing and acting, the same decision interval and the same competitors (leaf 1.1). Then

$$P^{\ast}_t(I) = \sup\big\lbrace J_{\mathrm{cap}} : \text{structures in the class with } I_{\mathrm{pred}} \le I, \text{ in the environment as it is at time } t \big\rbrace.$$

It cannot decrease with $I$. Free energy is **inaccessible without information** when $P^{\ast}_t(\infty) > P^{\ast}_t(0)$. Additional information **enables access to previously inaccessible free energy** when $P^{\ast}_t(I') > P^{\ast}_t(I)$ for some $I' > I$. Units: watts. The subscript $t$ records that the function depends on the state of the environment, which exploitation changes.

**(c) Literature term.** The value of information. In population biology: the gain in long-run growth rate from a cue, which cannot exceed the mutual information between cue and environment when all individuals share the cue (Donaldson-Matasci, Bergstrom and Lachmann 2010 (not read in full), their eq. 22), a limit that individual-level sensing can exceed (Rivoire and Leibler 2011 (not read in full)). In thermodynamics: the work obtainable with feedback exceeds the free-energy drop by at most $k_B T$ times the mutual information between system and memory (Parrondo 2023 (not read in full), eq. 29, where it is credited to Sagawa and Ueda). The nearest established use of the word "inaccessible": under constraints on the available control protocols, nonequilibrium free energy divides into an accessible part that can be extracted as work and an inaccessible part that must be dissipated, and the division extends to information acquired by measurement (Kolchinsky and Wolpert 2021 (not read in full)).

**(d) Commonly confused with.**

- **The free energy of the correlation itself.** A correlated pair holds $k_B T\,I[S;X]$ more free energy than its parts (section 2.2). That is "the correlation supplies the work" (K31a). The hypothesis is mainly about the other case, "the information points to fuel", where the fuel sets the energy scale and the information decides whether it is reached (K31b; leaf 1.2).
- **Efficiency.** At fixed memory, more predictive information means less wasted work (K04, K05). That is a smaller loss, not new access, and it cannot finance growth of capacity (K06).
- **Loss avoidance.** Information can protect a share of a fixed prize against competitors. Capability can then rise while access to the outside supply falls (K20, P09).
- **Net gain at one temperature.** A whole engine at one temperature cannot deliver more than its fuel supplies (KL01, KL07). Access is about which fuel a structure reaches, not about beating that bound.

**(e) Alternatives.**

| | Formalisation | Commits the programme to |
| --- | --- | --- |
| A | The access function $P^{\ast}_t(I)$: an optimum over a declared class | Declaring the class, and computing or bounding an optimum. Suits derivations |
| B | A comparison by intervention: capture by the actual structure, against capture when its relationship to the environment is scrambled and all else is held | An intervention in each model. Suits simulation. It gives one point on the curve, for the structures that happen to exist |
| C | Accessible free energy under protocol constraints | The formalism of Kolchinsky and Wolpert 2021 (not read in full). **Unsure** whether "inaccessible without information" in the owner's sense is an instance of it; only the abstract was read |

Recommendation: A for theory and B for models. The premise that any model must pose is $P^{\ast}_t(I') > P^{\ast}_t(I)$ strictly; the programme records that no model of the programme has yet posed it. What "capture" means is choice 9 in section 6.

### 3.9 "the return exceeds the physical costs of acquiring, maintaining and exercising that capability"

**(a) Plain language.** Over the time a structure holds a capability, the extra free energy it captures because of the capability is more than all the free energy spent on getting the information, keeping the record and acting on it.

**(b) Mathematics.** Three definitions and one condition.

- **Return** to raising predictive information from $I$ to $I'$: $P^{\ast}_t(I') - P^{\ast}_t(I)$ (W).
- **Cost function.** $C(I)$ is the least power needed to acquire, hold and use $I$ of predictive information by the deadline its use imposes, in a stated physical implementation (leaf 1.3). $C = C_{\mathrm{acq}} + C_{\mathrm{hold}} + C_{\mathrm{use}}$, matching the owner's "acquiring, maintaining and exercising". Units: watts.
- **Build cost.** $W_{\mathrm{build}}(I \to I')$ is the one-off free energy needed to construct the more capable structure (J).
- **The owner's condition**, as a statement about rates:

$$\operatorname{Net}_t(I') > \operatorname{Net}_t(I), \quad\text{that is,}\quad P^{\ast}_t(I') - P^{\ast}_t(I) \;>\; C(I') - C(I),$$

and, over the lifetime $\tau_{\mathrm{life}}$ of the capability (used only here), $\tau_{\mathrm{life}}\,[\operatorname{Net}_t(I') - \operatorname{Net}_t(I)] > W_{\mathrm{build}}(I \to I')$.

What is known about each cost term is listed in section 4.2.

**(c) Literature term.** Thermodynamic costs of measurement, memory and erasure (Parrondo 2023 (not read in full); Still 2020). "Self-financing" in the programme's July 2026 manuscript (K09 to K11). The programme's own name for the condition is "a predictive capability renews itself when its lifetime return exceeds its renewal cost" (P05).

**(d) Commonly confused with.**

- **Repaid and affordable.** A change can be afforded and sustained without ever repaying its cost, and a change that would repay can be out of reach of every structure that might make it (K17, leaf 1.4). What a surplus can establish depends on the reserve held at the moment of commitment (K16, P10).
- **Return to the bearer and return to others.** The condition is about the structure that pays. If others collect, it fails (K10, KL03, P22).
- **A threshold in the mean and presence in a finite system.** Just above its threshold the self-financing machine of the manuscript is empty 85 per cent of the time (K15).
- **Costs inside and outside the boundary.** A cost that falls outside the declared boundary, such as a blank memory supplied ready-made, does not appear in the account (Takahashi and Hayashi 2026, Proposition 1).

**(e) Alternatives.**

| | Condition | Commits the programme to |
| --- | --- | --- |
| A | Rate balance: the marginal return exceeds the marginal running cost | Steady operation. Ignores construction |
| B | Lifetime balance: A, and the build cost is repaid within the capability's lifetime | A lifetime and a build cost for each capability. This is the closest reading of the owner's sentence |
| C | Affordability: the reserve at the moment of commitment covers the build cost | A reserve variable. Necessary whether or not B holds |
| D | Selection: structures with the capability increase in number faster than those without | Reproduction. Applies only where copying is declared |

Recommendation: B as the reading of the owner's condition, with C stated as a separate necessary condition (it is "the means", section 3.12), and D used only where reproduction is part of the specification.

### 3.10 "consequential use" (from "accumulate and make consequential use of")

**(a) Plain language.** The information makes a difference to what becomes of the structure. Break the statistical relationship between the structure and its environment, keep everything else the same, and the structure captures less or lasts less long.

**(b) Mathematics.** An intervention replaces the joint law of $(S_t, X_t)$ by one in which the relationship is broken and each side keeps its own statistics; a sham makes the same kind of change without breaking it (leaf 6.3, step 3). The use is consequential if an outcome fixed in advance, the structure's persistence or its capture rate $J_{\mathrm{cap}}$, is lower under the intervention than under the sham by more than a margin fixed in advance.

**(c) Literature term.** Semantic information and the viability value of information (Kolchinsky and Wolpert 2018 (not read in full)). The same logic is the ledger's matched intervention (K12).

**(d) Commonly confused with.** Predictive information held (section 3.6): holding is not using. The source's "viability" is the negative entropy of the system's state distribution; the programme's outcome is persistence. The value can be negative.

**(e) Alternatives.** The outcome can be persistence, capture rate, or the source's viability function. Recommendation: persistence and capture rate, both reported. Whether the headline quantity should count only used information is choice 7 in section 6.

### 3.11 "autocatalytic", "self-reinforcing"

**(a) Operational meaning.** In this programme, autocatalytic accumulation means that a predictive capability contributes through physical capture to the formation of further predictive capability. Count increases in the record sustained by the population separately from increases in the number of copies.

**(b) Test.** For a transition between two sustained levels, identify the resource, the physical record, the recipient of the return and the time of commitment. Establish both links by derivation or matched interventions.

1. Disrupt the record's relation to its target against a sham with comparable physical costs. Identify how much useful capture depends on that relation. Check independently what a lower-information alternative can obtain (§3.8).
2. From the same state after the gain, compare retention of the incremental return with diversion to an accounted sink. Hold the external supply law, opportunities for variation and observation time fixed. Measure the change in the probability or rate of the next sustained advance. An equal replacement transfer tests whether the effect is mediated by the available energy.

A positive effect through both links establishes feedback over the tested range. A separate comparison holds resources fixed and varies the environmental consequences of exploitation (§3.16). Report which links are identified. Acceleration of the curve, instability near zero and growth without a ceiling are separate hypotheses.

The chemical definitions the word comes from:

- **Stoichiometric.** A set of species and reactions is autocatalytic if every reaction in it has at least one reactant and one product in the set, and some combination of its reactions yields a net increase of every species in the set (Blokhuis, Lacoste and Nghe 2020 (not read in full)).
- **Kinetic.** Autocatalysis is catalysis of a reaction by one of its own products: the product raises the rate. Blokhuis, Lacoste and Nghe 2020 (not read in full) report this as the IUPAC definition and note that stoichiometry is necessary and not sufficient; whether a small amount grows or goes extinct depends on rates.
- **Collective.** A set of reactions is reflexively autocatalytic and food-generated (a RAF set) if every reaction in it is catalysed by a molecule that the set can build from a food set, and all its reactants can be built from the food set (Hordijk and Steel 2004 (not read in full), as restated by Hordijk 2023 (not read in full)). Rates do not enter this definition.

The correspondence the owner's sentence draws: the "autocatalyst" is predictive capability; the "food" is free energy together with environmental structure not yet exploited.

**(c) Literature term.** Autocatalysis; positive feedback. In the ledgers: self-financing, with a threshold (K09) and an optimum of reinvestment (K10).

**(d) Commonly confused with.**

- **Acceleration.** Under pure selection a mean can accelerate with no self-amplification (K08). A growth law cannot identify self-reinforcement (X01).
- **A supply that grows for other reasons.** An interior optimum of reinvestment is evidence of a supply that grows with the predictor, and vanishes when the supply is held constant (K14).
- **Selection among fixed variants.** Selection and within-lineage change separate exactly (K07). A rising mean under selection does not show that prediction builds more prediction.
- **Replication of structures.** Structures that copy themselves grow autocatalytically in number. If each copy holds the same information, nothing in section 3.7 has accumulated.
- **Recurrence** (section 3.16). Feedback can operate over a finite range below a ceiling. Record separately whether earlier exploitation creates a new opportunity.

**(e) Alternatives.**

| | Criterion | Commits the programme to |
| --- | --- | --- |
| A | Instability of zero: a seeded amount grows when a threshold is exceeded | A threshold condition, as in K09. Says nothing above the first step |
| B | Intervention: set the level higher by a matched transfer and see whether the gain rate rises, with the control that an equal transfer from any source does the same (K16) | Interventions in each model. Tests the loop directly |
| C | The stoichiometric definition applied to a network of capabilities | A network description of capabilities, which the programme does not have |
| D | Growth without ceiling | The same burden as P3 in section 3.7 |

Use B for the feedback test. A addresses entry near zero. D is a separate question about growth without a ceiling.

### 3.12 "the means" and "the opportunity"

The owner's words:

> The means. Sufficient accessible free energy to finance the development and maintenance of a more capable system.
>
> The opportunity. Some remaining or newly generated environmental structure whose exploitation makes that additional capability worthwhile.

**(a) Plain language.** The means: enough free energy in hand, at the time it is needed, to build a more capable structure and keep it running. The opportunity: something still in the environment that is worth predicting and is not yet predicted.

**(b) Mathematics.** For a step from $I$ to $I' > I$ at time $t$:

- **The means** holds when $\mathcal{F}_{\mathrm{res}}(t) \ge W_{\mathrm{build}}(I \to I')$ and the capture available at $I'$ covers its running cost: $P^{\ast}_t(I') \ge C(I')$.
- **The opportunity** holds when the step pays: $\operatorname{Net}_t(I') > \operatorname{Net}_t(I)$. A necessary condition is unexploited structure: the environment's future must hold information that structures at level $I$ do not, and capturable free energy must depend on it.
- **"The process itself contributes to producing both"** means that $\mathcal{F}_{\mathrm{res}}(t)$ and $\operatorname{Net}_t$ depend on earlier exploitation: the means because earlier capture filled the reserve, the opportunity because earlier exploitation changed the environment and with it $P^{\ast}_t$.

**(c) Literature term.** None settled. For the means, the ledgers' finding is that what matters is the reserve held at the moment of commitment (K16, P10). For the opportunity, the nearest established ideas are the value of information (section 3.8) and niche construction (programme, leaf 6.1).

**(d) Commonly confused with.**

- **Means and return.** A change can be affordable and never repaid (K17).
- **Means earned by predicting and means from anywhere.** An equal reserve from a donor does the same (K16).
- **Opportunity and predictability.** The environment can become more predictable, by one measure, while what can be gained by predicting it falls (K22).
- **An opportunity generated and one placed by hand.** In the earlier ladder models the sequence of opportunities was prescribed (P01 to P04).

**(e) Alternatives.** The opportunity can be measured in bits (unexploited predictable structure) or in watts (the net return to the next step). Recommendation: watts, with bits reported beside it, because K17 and K22 show the two can move in opposite directions.

### 3.13 "Emergence"

The owner's words: "Emergence. Why predictive information begins accumulating in physical systems at all."

**(a) Plain language.** The onset: the passage from structures that hold only what any passive part of the medium would hold, to structures whose predictive information is rising.

**(b) Mathematics.** Fix a passive baseline $I_{\mathrm{base}}(t)$ (used only here): the value of $\mathcal{I}$ for a fixed reader that does not adapt. Onset occurs at the first time $t_{\mathrm{on}}$ (used only here) from which $\mathcal{I}(t) - I_{\mathrm{base}}(t) \ge \delta$ holds for at least $\tau_{\mathrm{sus}}$. The quantity that answers the question is the set of parameter values $\theta$ for which onset occurs with non-zero probability, and its boundary. The owner's second clarification separates two onsets: of accumulation in a system whose parts can already encode (this section), and of the capacity to encode at all, which is treated as a limit (section 3.18).

**(c) Literature term.** "Emergence" has no settled technical definition, and this draft does not use one. For the onset of a record in driven matter the literature says memory formation or acquisition (`literature/map.md`, "Acquisition"). The ledger says "seeding" (K13).

**(d) Commonly confused with.**

- **Non-zero predictive information.** When the drive is correlated in time, almost every response channel is predictive to some degree (K03), and a thermal switch holds predictive information with no design (K29). So "greater than zero" cannot be the criterion. The baseline is there for this reason.
- **Self-organisation of a pattern.** A pattern can form and hold no information about anything outside itself.
- **Origin of record capacity.** A system may start with degrees of freedom capable of retaining records. Deriving how such degrees of freedom become available is a separate boundary question (§3.18).

**(e) Alternatives.** Onset relative to zero (excluded by K03); onset relative to a passive baseline (recommended); the origin of record-holding itself (a limit, by the owner's second clarification).

### 3.14 "Localization"

The owner's words: "Localization. Why information about an extended environment becomes concentrated within particular persistent structures."

**(a) Plain language.** Of all the information that the matter in the system holds about the environment's future, a disproportionate share sits in a few bounded, lasting structures, and not spread evenly through the medium.

**(b) Mathematics.** Let $S^{\mathrm{all}}_t$ be the joint state of all qualifying structures in a region and $M_t$ the state of the medium in the same region. Two measures, for a declared target $Y$:

- **Share.** $\Lambda_{\mathrm{loc}}(t) = I[S^{\mathrm{all}}_t; Y] \,/\, I[(S^{\mathrm{all}}_t, M_t); Y]$, between 0 and 1.
- **Concentration.** The share divided by the fraction of the region's volume (or of its degrees of freedom) that the structures occupy. Information is concentrated when this exceeds 1.

Localisation, as a process, is a rise of either over time. The programme's reporting rule also asks for what a structure together with its environmental record holds (leaf 0.1).

**(c) Literature term.** None established for this quantity; both measures are this draft's proposals. Neighbours: information-theoretic individuality (Krakauer et al. 2020 (not read in full)); measures of information in patterns, which concern the pattern itself and not what it says about a varying supply (`literature/map.md`, "Information in reaction-diffusion spots").

**(d) Commonly confused with.**

- **A localised pattern.** A compact structure need not hold more than the medium. In the programme's reaction-diffusion model the comparison is unresolved (I001, X08).
- **Information held by single structures and by their number.** In that model the information that mattered to persistence was held in how many pulses a region carried (P26).
- **Privacy.** Whether others can read a record is a separate property (P22).

**(e) Alternatives.** Share; concentration; or the individuality measures of Krakauer et al. 2020 (not read in full), which concern how well a structure's own past predicts its own future and not what it holds about the environment. Recommendation: share and concentration together, compared away from the ceiling (X08).

### 3.15 "Directionality"

The owner's words: "Directionality. Why the frontier of predictive capability might advance over time, even while simpler systems remain successful."

**(a) Plain language.** The best sustained predictive capability in the system goes up over time by more than variation alone would carry it, while structures of low capability stay common.

**(b) Mathematics.** Two conditions on the same run.

- **Advance.** $I_{\mathrm{front}}(t_2) - I_{\mathrm{front}}(t_1)$ exceeds, by $\delta$, the same difference in a matched population in which the record affects nothing (the neutral null, P24).
- **Coexistence.** The fraction of structures whose predictive information is within $\delta$ of the passive baseline stays above a level fixed in advance.

**(c) Literature term.** Passive and driven trends: in a driven trend a bias acts across lineages; in a passive trend the mean rises only because a boundary blocks change in one direction (McShea 1994 (not read in full)). Knoll and Bambach 2000 (not read in full) discuss ecological complexity and the use of ecospace. Neither measures predictive information. Both were read as abstracts only.

**(d) Commonly confused with.**

- **A rising maximum.** With unbiased variation and branching alone, the extreme of a population advances (Roberts 2013 (not read in full), which the programme treats as a warning and not a matched null). A frontier of heritable capacity rises with no advantage to capacity (P24).
- **A growth law as a signature** (X01).
- **An arms race.** A frontier can rise under loss avoidance while access to the outside supply falls (K20, P16).
- **A ratchet.** Direction is about why a capability arises more often than otherwise. A ratchet is about why it is hard to lose (leaf 4.1).

**(e) Alternatives.** The null against which advance is judged: a neutral matched population (shows that capacity matters to persistence); a fixed reader (shows that structures changed, not only the environment); removal of the advantage of forecasting (tests the cause). Recommendation: the neutral null for the observation, the removal test for the cause, as in leaf 6.3.

### 3.16 "Recurrence"

The owner's words: "Recurrence. Why successive advances might generate the conditions for further advances."

**(a) Plain language.** A capability enables further capture. Some of its net return then contributes to a further gain in capability. This relation may recur over a finite range. A stronger hypothesis is that exploitation also improves the opportunity for the next gain.

**(b) Mathematics.** For $m$ sustained advances in §4.1, test every link $j\to j+1$, with $1\le j<m$.

- **Means.** Compare the next transition with the prior incremental surplus retained and diverted, using the same starting state at the intervention and matched external budgets. A positive effect on the probability or rate of the next advance supports financing through that return (§3.11).
- **Opportunity.** With reserves matched, compare the incremental net value of the same next capability in the modified environment and in a counterfactual where that modification is prevented. The difference tests whether exploitation made the successor more valuable. Account for the work needed to implement the comparison. If separation is infeasible, report the stronger claim as unresolved.

**(c) Literature term.** None settled. Neighbours: niche construction; cross-feeding, where consumers' by-products open niches for others without any information (KL08); open-ended evolution. In the programme: "where the ladder comes from" (leaf 3.1).

**(d) Commonly confused with.**

- **Recurrence in dynamics** (a state revisited). Here it is a relation recurring at successive levels, not a state returning.
- **Repetition of one advance.** The same apparatus replacing itself is persistence (programme, section 3).
- **A sequence placed by hand** (P01 to P04).
- **Self-reinforcement** (section 3.11).

**(e) Alternatives.**

| | Criterion | Commits the programme to |
| --- | --- | --- |
| A | At least two successive advances not placed by hand | A finite demonstration. The ledgers so far have one further step at most (P17, P21, P25) |
| B | The counterfactual: exploitation raises the chance of the next opportunity | A frozen-environment control in each model |
| C | Advances without end | The same burden as P3 in section 3.7 |

Use A with the feedback test in §3.11 for the finite example. B tests the additional claim that exploitation generates opportunity. C concerns growth without bound.

### 3.17 "Compression and reach"

The owner's words: "Compression and reach. Why increasingly general representations might allow a system to predict more of its environment per unit of information retained."

**(a) Plain language.** Compression: keeping only what bears on the futures that matter. Reach: how much of the environment, counted as distinct places, times or events, each retained bit lets a structure forecast to a stated accuracy.

**(b) Mathematics.**

- **Compression.** The information bottleneck: among ways of mapping what is observed, $X_{\mathrm{obs}}$ (used only here), to a record $S$, choose the one that minimises $I[S; X_{\mathrm{obs}}] - \beta_{\mathrm{IB}}\,I[S; Y]$. The form is as given in Still 2020, eqs. 9 and 10, where $\beta_{\mathrm{IB}}$ is a ratio of temperatures; the method is due to Tishby, Pereira and Bialek 2000 (not read in full). A measure of how compressed a given record is: the predictive fraction $I_{\mathrm{pred}}/I_{\mathrm{mem}}$.
- **Reach.** Fix in advance a set of targets $Y_1, \dots, Y_n$ (events at different places or times), an accuracy and a deadline. The extent $L$ of a record is the number of targets it forecasts to that accuracy by the deadline. $B$ is the bits retained. Reach is $L/B$. It rises under a change exactly when the change's $\Delta L/\Delta B$ exceeds the current $L/B$ (K27).

**(c) Literature term.** Compression: information bottleneck; rate-distortion theory; causal states as the least record that predicts as well as the whole past (Shalizi and Crutchfield 2001 (not read in full)). Compression has a thermodynamic derivation only as the minimiser of a dissipation bound, with the relevant variable fixed in advance (Still 2020; KL02). Reach: no established term. It is the programme's own (leaf 4; K26, K27).

**(d) Commonly confused with.**

- **Reach and predictive information.** One further bit that settles a ninth site raises predictive information from one bit to two and lowers reach from 8 to 4.5 (K27).
- **Reach and lead.** Lead is how far ahead one target lies. Reach counts targets per bit.
- **Summed information.** Adding a record's information over many targets counts shared information more than once (X18, K27).
- **Lossless compression** of data. Compression here discards what is irrelevant to the target.

**(e) Alternatives.** For $B$: the memory $I_{\mathrm{mem}}$, the entropy of the record $H[S]$, or the capacity. For $L$: a count of targets, or the volume and time span they cover. Recommendation: $B = I_{\mathrm{mem}}$ and $L$ as a count over a declared target set. **Unsure:** "more of its environment" needs a way of measuring an amount of environment, and this draft knows no principled one. The target set is a choice of the observer. Choice 12 in section 6.

### 3.18 "Limits"

The owner's words: "Limits. How environmental structure, available free energy, physical costs and the accessibility of transitions determine how far the process can develop." And, from the second clarification: "the limits around where that could or could not occur".

**(a) Plain language.** Ceilings on how much predictive information can be sustained, and the boundary below which the process cannot start, each stated in terms of the four things the owner lists.

**(b) Mathematics.** The quantity is the greatest sustainable level, $\sup_t I_{\mathrm{front}}(t)$, as a function of the parameters $\theta$, and the boundary of the set of $\theta$ where onset is possible (section 3.13). One bound for each of the owner's four determinants:

| Determinant | Form of the bound | Status |
| --- | --- | --- |
| Environmental structure | $I_{\mathrm{pred}}$ is at most what the environment's past holds about its future, and at most the memory (section 3.6) | Known without feedback (K01, K02). With feedback, altered (P20) |
| Available free energy | $C(I) \le$ the power available to the structure | A definition of sustainability. $C(I)$ is known only in pieces (section 4.2) |
| Physical costs | An upper bound on additional work falls to or below a lower bound on additional lifetime cost | Excludes strict self-financing through that route, if the bounds apply to the same devices and interval (§4.2) |
| Accessibility of transitions | The step to $I'$ is reachable from the present state: the reserve covers $W_{\mathrm{build}}$ and intermediate states are viable | **Unsure.** No settled formalisation. Candidates: an affordability condition (K16, K17); a requirement that sensing and acting change together (K30, P14) |

**(c) Literature term.** Bounds on prediction from the environment's own statistics; thermodynamic bounds on information engines (KL01, KL07).

**(d) Commonly confused with.** A plateau and a limit: a plateau can mean that the present design is exhausted, that a successor lies beyond an unaffordable transition, or that the environment lacks what every successor needs (programme, section 5).

**(e) Alternatives.** None proposed. The lower boundary, where record-holding can first arise, is recorded in the programme as open.

### 3.19 Feasibility, accessibility and likelihood

A consistent energy and entropy balance is necessary. An existence result also needs a reachable sequence of physical transitions and an identified feedback mechanism. The primary conjecture in §4.1 concerns a nonempty set of systems. Its truth would leave prevalence open.

| Question | Evidence |
| --- | --- |
| Can a prepared system operate? | Account for the preparation and show that an established configuration can maintain the record and finance a successor over the stated interval. |
| Can the system start? | From an independently specified initial ensemble, establish access to the operating regime within the available time and resources. Include the costs of assembly. |
| How often and for how long? | Estimate entry times, persistence, transitions, reversals and failure probabilities, conditional on the preparation. |

A maintained seed may be inaccessible from a simpler start. A state that is easy to reach may be short-lived. A feasible process can be rare. Section 4.4 treats stronger statistical claims separately. No extremum principle for entropy production is assumed.

## 4. The goals as formal statements

Every item carries one of four labels: **Definition**; **Known result**, with its source and conditions; **Conjecture (ours)**; **Open choice**, with the number of the choice in section 6. A known result is known only under its conditions. No conjecture below has been shown.

### 4.1 Existence, characterisation and dynamics

The observable is the predictive information held in local physical records. A rise is a result in its own right. The central existence test adds a condition on how one gain helps produce another. Report the two findings separately.

**Definition 4.1.1 (what is fixed before any run).**

1. A driven specification $\mathfrak{S}$ (sections 2.1, 2.2). No rule in it refers to prediction, information or complexity. It states which of the four capacities, holding a record, copying, variation and selection, are supplied (leaf 0.2).
2. The identification rule $\mathcal{G}$, the units, and the persistence window $\tau_{\mathrm{sus}}$ (section 3.4).
3. The target map $f$, the lead $\tau$ and the window $\tau_{\mathrm{win}}$ (section 3.6), justified by physical timescales.
4. The relaxation time $\tau_{\mathrm{relax}}$, and how it was obtained.
5. The frontier of §3.7 and the median. State eligibility, the census schedule and the minimum population fraction.
6. A finite horizon with windows $W_0,\ldots,W_m$ starting after fixed-reader relaxation. Report sensitivity to the window length and the frontier fraction.
7. The margin $\delta$, the estimator of mutual information, and its calibration on a case with a known answer.
8. The nulls of Definition 4.1.3.

**Definition 4.1.2 (two curves).** The **native curve** is $\mathcal{I}(t)$ computed with each structure scored against its own environment as that environment is at time $t$. The **common-task curve** is $\mathcal{I}(t)$ with structures taken at different times scored against environment histories drawn from one fixed law. An unchanged structure can gain on the native curve merely because its environment became more predictable; the common-task curve does not move in that case (K22, X10).

**Definition 4.1.3 (nulls).**

- **N0, relaxation.** The window starts after $\tau_{\mathrm{relax}}$, so the rise is not a fixed structure settling to its ceiling.
- **N1, fixed reader.** The same specification, scored for a reader whose response to its environment is frozen as it was at $t_1$. It shows how much of a rise is the environment changing and how much is the structures changing.
- **N2, neutral.** A matched specification in which the record a structure holds has no effect on what persists. It shows how much of a rise variation alone produces (P24).

**Definition 4.1.4 (progression).** Fix the finite observation protocol of §4.1.1, including $m+1$ successive windows $W_0,\ldots,W_m$ and margin $\delta>0$. Let $M_\omega(W)$ denote the population frontier of §3.7 in history $\omega$. Estimate the type scores across held-out occurrences, then evaluate the composition of each realised population. Put $\Delta_j M=M_\omega(W_j)-M_\omega(W_{j-1})$.

$$A_{m,\delta}=\{\omega:\ \Delta_j M\geq\delta\ \text{for every }1\leq j\leq m\}.$$

Use $m=1$ for one advance and $m\geq2$ for progression. A required census without eligible structures fails the event. Include flat runs, reversals and extinctions in the denominator. The probability law includes the specified initial distribution, thermal noise and any stochastic drive.

**Definition 4.1.5 (evidence beyond the controls).** Report the raw event and the controlled comparison separately. For physically paired histories, test at every step on native and common tasks

$$\Delta_j M-\max(0,\Delta_j M_{\mathrm{fixed}},\Delta_j M_{\mathrm{neutral}})\geq\delta.$$

If no justified pairing exists, compare the event probabilities across arms and state the margin for that comparison separately. Quantify estimation uncertainty. A single favourable path cannot exclude passive variation.

**1. Existence.** Fix the initial preparation $\rho_0$, observation protocol, size and budgets. Let $\Theta_{\mathrm{phys}}$ be the family of admissible physical parameters in §2. For $m\ge2$ define

$$\Theta_{\mathrm{rec}}(\rho_0)=\left\{\theta\in\Theta_{\mathrm{phys}}:\Pr_{\theta,\rho_0}(A_{m,\delta})>0\ \land\ \mathcal{B}_{\theta,\rho_0}\right\}.$$

Here $\mathcal{B}_{\theta,\rho_0}$ denotes the following conditions on that same sequence.

- The physical specification conserves energy and accounts for material flows, the reservoirs and any external drive. Mean total entropy production over the interval is positive. Removing the observer leaves every transition rate unchanged. The sequence of rewards or opportunities cannot be imposed by hand.
- The gains survive the controls. A comparison at fixed physical capabilities and deadline shows what a simpler alternative could capture (§3.8). Separate newly accessible supply from redistribution and avoided losses.
- The reserve covers construction at commitment. At each step the additional capture exceeds the incremental lifetime cost, $\Delta W_{\mathrm{captured}}>\Delta C_{\mathrm{life}}$, in the same energy units and with each cost counted once.
- For each pair of successive gains, retaining some of the earlier return causally promotes the next gain (§3.11). Derive that dependence from the transition rules or test it by a matched intervention. Two gains establish at most one such link. Report how many links are demonstrated.

**Conjecture 4.1 (open).** For at least one declared preparation, $\Theta_{\mathrm{rec}}(\rho_0)\ne\varnothing$. The summary suppresses the fixed argument $\rho_0$. A finite example suffices. If a seed is supplied, identify it and account for its initial stores. That example establishes feasibility from the seeded start. Entry without that seed requires a separate demonstration.

**2. Characterisation.** For the same preparation, observations and budgets, suppress the fixed argument and seek bounds

$$\Theta_{\mathrm{suff}}\subseteq\Theta_{\mathrm{rec}}\subseteq\Theta_{\mathrm{nec}}.$$

A construction establishes a sufficient case. An exclusion must apply to every admissible implementation in the excluded region. Failure to find an example in a finite search leaves the unexamined region open. Section 4.2 gives an energy bound. Derive distinct constraints on construction, ongoing operation and access to the next capability.

**3. Dynamics.** Define the active regime $G$ in physical terms before observation, including the operational record, available reserves and relevant coupling. Specify dwell times to distinguish sustained transitions from brief crossings. Let $T_{\mathrm{entry}}$ and $T_{\mathrm{exit}}$ be the first qualifying entrance into and exit from $G$, respectively. Use $+\infty$ when the event never occurs. Starting outside $G$ and starting from a declared preparation inside it give different functions at fixed $\theta$.

$$p_{\mathrm{entry}}(t)=\Pr_{\theta,\rho_0}(T_{\mathrm{entry}}\le t),\qquad p_{\mathrm{persist}}(t)=\Pr_{\theta,\rho_{\mathrm{active}}}(T_{\mathrm{exit}}>t).$$

Measure waiting times to successive advances, changes in their rates, reversals, loss and the sustainable ceiling. Entry into $G$ is a diagnostic. Identifying feedback still requires the causal test. Separately test whether earlier exploitation increased the value of later prediction (Conjecture 4.2c). High-probability limits are optional extensions (§4.4).

**Open choices** bearing on 4.1: what "progressive" requires (choice 2); memory or predictive information (choice 3); what the environment is (choice 4); the rule for structures (choice 5); the statistic (choice 6).

**Unsure.** (i) The common-task curve needs structures to be scored against environment histories they did not live through. When the environment is partly made by the structures, it is not clear that this can be done without changing the structures. (ii) A unit's distribution is conditional on the unit being present. A rise in $I_{\mathrm{typ}}$ can therefore come from structures with less information disappearing, with no structure gaining any. The owner's words ("some of those structures naturally come to embody increasingly extensive and accurate representations") do not say whether that counts. It is part of choice 6.

### 4.2 The central hypothesis as relations between measurable quantities

The hypothesis has five sentences. Each is taken in turn.

#### Cost constraint. "The capacity to acquire and maintain predictive information is constrained by access to free energy."

**Definition 4.2.1.** The cost function $C(I)$ of section 3.9. A structure that sustains predictive information $I$ must receive at least $C(I)$: $J_{\mathrm{cap}} \ge C(I)$, unless part of the cost is met outside the declared boundary.

**Known results** on the parts of $C(I)$. None gives $C(I)$ whole.

| Part | Result | Source | Conditions |
| --- | --- | --- | --- |
| Acquiring | Forming a memory that holds $I_{\mathrm{mem}}$ about an observable releases heat of at least $k_B T\,I_{\mathrm{mem}}$ | Still 2020, eq. 5 | A cyclic engine under external protocols; memory formed at temperature $T$; cycles independent |
| Acquiring | Measurement costs work of at least the free-energy change of the memory plus $k_B T$ times the information gained | Parrondo 2023 (not read in full), eq. 40 | One bath; an ideal classical measurement |
| Acquiring | The learning rate is at most the entropy production due to the sensor's jumps | Barato, Hartich and Seifert 2014 (not read in full), eq. 7 | Bipartite steady state; the external process is unaffected by the sensor. Whether the learning rate measures the quality of sensing is disputed (Brittain, Jones and Ouldridge 2017 (not read in full)) |
| Acquiring | **Disputed; not a known result.** Takahashi and Hayashi 2026, Lemma 1, bound the information a learner's final state holds about its data *given its initial state* by the learner's entropy change plus heat over $T$. An equilibrium example in which that conditional quantity is 0.0913 bits while heat and entropy change are both zero shows the lemma fails as stated (pull request 4, `theory/retained-information.md`, alert C27; checked independently by the coordinating session). What the cited derivation supports is narrower: for a target that does not change, the *net change* in information held, $I[W';Z]-I[W;Z]$, is bounded in this way | Goldt and Seifert 2017 (not read in full), supplement, through a tool's account | Learner and data bipartite; local detailed balance; static target. With an open boundary even this gives no cap on heat inside the boundary (Takahashi and Hayashi, Proposition 1) |
| Maintaining | No lower bound per unit time that holds in general is known to the programme (leaf 1.3). In one class of models, records that persist longer without energy barriers go with higher entropy production | Tzelios and Bishop 2021 (not read in full) | An observed trend under numerical optimisation, not a proved inequality |
| Carrying what is not predictive | The work dissipated in one work step is $k_B T\,(I_{\mathrm{mem}} - I_{\mathrm{pred}})$; over a whole protocol that sum is a lower bound on dissipation | Still et al. 2012; K04 | Section 2.4, assumptions 3 to 6 |
| Exercising | With memory at temperature $T$ and extraction at $T'$ (the source's symbol), the heat absorbed in extraction is at most $k_B T'\,I_{\mathrm{rel}}$, with $I_{\mathrm{rel}}$ the information about the variable the extraction acts on; one cycle dissipates at least $k_B\,(T\,I_{\mathrm{mem}} - T'\,I_{\mathrm{rel}})$ | Still 2020, eqs. 6 and 8 | As the first row. At $T' = T$ the best case is break-even (KL01) |

**Known result (K05).** At fixed memory and protocol, one more predictive nat lowers dissipated power by one $k_B T$ per update; only a fraction becomes usable power, and that fraction has to be realised separately. Conditions as stated in K05.

#### Access constraint. "The capacity to access free energy is reciprocally constrained by predictive information."

**Definition 4.2.2.** The access function $P^{\ast}_t(I)$ of section 3.8. The constraint is $J_{\mathrm{cap}} \le P^{\ast}_t(I_{\mathrm{pred}})$.

**Known results** on the shape of the access function, each for one setting.

| Setting | Result | Source | Conditions |
| --- | --- | --- | --- |
| The correlation is the fuel | Mean work per extraction is at most $k_B T \ln 2$ per bit of mutual information | K31(a); Parrondo 2023 (not read in full), eq. 29 | One bath; cyclic control; no other work source |
| A cue points to fuel | Reaching expected payoff $g$ (used only here) needs information of at least the rate-distortion function for that payoff | K31(b) | As stated in K31. The ledger records that both parts of K31 are standard and owe a check against the literature |
| One engine | The greatest mean gross work per stroke is proportional to the mean squared posterior of the direction of motion, which is bounded by a function of the information held; no information gives no work | K33 | A designed controller on a published model engine; gross work, with sensing, reset and construction not counted |
| Replicators without sensors | The gain in the bound on production is proportional to the mutual information between a chemical trace and the next environment, for positively correlated environments | KL05 | Read through a tool's account |
| Populations | The gain in long-run growth rate from a cue is at most the mutual information between cue and environment, with equality under proportional betting | Donaldson-Matasci, Bergstrom and Lachmann 2010 (not read in full) | Environment and cue independent across generations; all individuals share the cue |
| Any one task | The best return is concave in the information budget | K32 | Fixed states, actions and payoffs; free mixing of strategies. Not for one sequence of physical designs, nor under a hard limit on record states |
| One temperature | Input power is at least transduced power plus $k_B T$ times the information flow, which is at least output power. The whole delivers no more than its fuel supplies | KL07, KL01 | Two coupled subsystems, each with its own chemical reservoir, at steady state |
| Autonomous finite devices | Do not reach the information-theoretic bounds on work | Boyd, Mandal and Crutchfield 2017 (not read in full) | Finite-state ratchets reading a tape |

#### Premise. "Where additional predictive information enables access to previously inaccessible free energy"

**Definition 4.2.3 (the premise).** The premise holds at time $t$ and level $I$ if $P^{\ast}_t(I') > P^{\ast}_t(I)$ for some $I' > I$.

**Known result.** In a linear model with supplied predictors, prediction beyond tracking the present has value only when the supply has more than one decaying mode and the lead between commitment and use lies between them (P27). The programme records that no model of the programme has yet posed the premise: each offered its whole supply to any consumer.

**Conjecture 4.2a (ours).** There are driven specifications in the class of section 2 in which the premise holds for physical reasons alone, such as travel time and the duration of an opportunity, with no reward attached to forecasting.

#### Threshold. "and the resulting return exceeds the physical costs of acquiring, maintaining and exercising that capability, conditions exist for its persistence and further development."

**Definition 4.2.4 (threshold condition for a step from $I$ to $I'$ at time $t$).** All three of: the premise (Definition 4.2.3); the lifetime balance (section 3.9, alternative B), evaluated for the structure that bears the cost; the means (section 3.12).

**Known result (K09).** Under the reinvestment law of the July 2026 manuscript, with reinvestment fraction $\eta$, return $\alpha$ per nat, construction cost $\ell_{\mathrm{nat}}$ per nat, loss rate $\gamma_{\mathrm{loss}}$ and ceiling $I_{\mathrm{ceil}}$, predictive information persists exactly when

$$\mathcal{R} = \frac{\eta\,\alpha}{\ell_{\mathrm{nat}}\,\gamma_{\mathrm{loss}}} > 1,$$

and then settles at $I_{\mathrm{ceil}}\,(1 - 1/\mathcal{R})$. Conditions, as the ledger states them: the stated logistic reinvestment law, which is not derived from Still's relation alone; a seeded, deterministic limit. In the finite network just above threshold the machine is empty most of the time (K15). The ledger entry names the law and does not write it out, and this draft has not opened the manuscript.

**Known results that qualify the threshold.**

- The best reinvestment fraction exists only when returns are private and reinvesting raises future supply; with supply held constant the optimum is no reinvestment (K10, K14).
- What a surplus can establish depends on the reserve at the moment of commitment, not on how it was earned (K16). A change can be afforded without being repaid, and predictive information can rise while surplus falls (K17). Reserves that make a gain affordable also make overwriting a working capability affordable (K18).

**Conjecture 4.2b (ours).** In a specification of the class of section 2, if the threshold condition holds for a step from $I$ to $I'$, then structures at level $I'$ become established with a probability bounded away from zero and persist for at least $\tau_{\mathrm{sus}}$. This formalises "conditions exist for its persistence". "Further development" requires the condition to hold again at $I'$, which is recurrence (section 3.16).

#### Self-reinforcement. "these reciprocal constraints may give rise to an autocatalytic process in which increasing access to free energy supports increasingly capable representations of the environment, which in turn enable access to further free energy."

**Definition 4.2.5.** Self-reinforcement is the causal contribution of earlier capture to subsequent capability through the mechanism in §3.11.

**Definition 4.2.6 (bounds on a transition).** With no other subsidy, a sustained level requires attainable capture sufficient to cover its running cost. The condition $C(I)\leq P_t^\ast(I)$ is a necessary screening bound under a common specification. The devices attaining the two optima may differ. Exhibit a single feasible implementation with sufficient reserves when costs fall due (§3.12).

For a proposed advance and fixed lifetime, suppose $U_W$ bounds its additional capturable work from above and $L_C$ bounds the incremental costs from below, over the same admissible devices, supply, actions and time budget. If $U_W\leq L_C$, this class excludes a strictly self-financing advance by that route. The reverse inequality leaves feasibility open. Derive the bounds independently from the source, kinetics, retention, construction and loss mechanisms. Specify any measure of complexity used in a threshold.

**Fixed task (K32).** Under the stated mixing assumptions, concave attainable return and convex cost give a concave net return. After the marginal net return becomes nonpositive it cannot become positive again along that same curve. Several profitable increments may precede that point. K09 supplies one example with a ceiling. Establish separately whether exploitation changes the opportunity for a successor (§4.2c).

**Known results that bear on the loop.**

- **K06.** When memory grows along with prediction, the Still term vanishes; prediction then pays only through additional harvesting, lower residual loss or lower operating cost. Efficiency can finance refinement within fixed capacity; it cannot finance open-ended growth. This is why the hypothesis rests on access.
- **K07.** The change in mean predictive information is its covariance with persistence rate plus the mean within-lineage change. Selection cannot create values beyond those variation already supplies. In symbols (our transcription): $\frac{d}{dt}\overline{I} = \operatorname{Cov}(r_u, I^{u}) + \overline{dI^{u}/dt}$, the bar denoting the mean over the population of units.
- **K08.** Under pure selection the mean can accelerate. Acceleration is not evidence of self-amplification.
- **K01, K02.** For an exogenous first-order Markov environment without feedback, memory and one-step predictability bound what can be held about the future. A fixed bound allows multiple gains below it. Extending the prediction horizon alone cannot enlarge that bound.

**Conjecture 4.2c (ours). The central hypothesis in its strongest form.** There are driven specifications in the class of section 2, with no rule referring to prediction, in which over a range of levels covering more than one advance: (i) the premise holds at each level; (ii) the threshold condition holds at each level for the structures that bear the cost; (iii) the process is self-reinforcing; and (iv) exploitation at one level raises $\operatorname{Net}_t$ at the next above what it would be had the environment been left as it was. Part (iv) is "the process itself contributes to producing both of these conditions".

**How the ledger entries named in the brief enter.**

| Entry | Enters as |
| --- | --- |
| K01, K02 | Bounds on the attainable levels of $I_{\mathrm{pred}}$, and so on the domain of $P^{\ast}_t$, when there is no feedback. A limit (section 3.18) |
| K04 | One cost term in $C(I)$: carrying what is not predictive |
| K05 | The marginal saving from one predictive nat at fixed memory, and the warning that a saving is not usable work until something recovers it |
| K06 | The reason the premise is needed: efficiency alone cannot finance growth of capacity |
| K07 | Selection can change a mean without producing a new capability (§4.4, C4) |
| K08 | A caution on reading growth curves |
| K09 | The threshold, for one designed machine in a seeded mean-field limit |
| K10 | A condition on self-reinforcement: returns must stay with whoever paid, and supply must grow with the predictor |

### 4.3 The six things to explain

Each is given as a formal question with the quantity that would answer it. The owner's wording of each is quoted in sections 3.13 to 3.18.

#### Emergence

- **Definition.** Onset relative to a passive baseline (section 3.13).
- **Formal question.** For which parameter values $\theta$ does onset occur with non-zero probability, and how does that probability depend on the supply, the retention time of the record and the coupling between structure and environment?
- **Quantity that answers it.** The onset probability by a stated time, as a function of $\theta$, and the boundary of the set where it is non-zero.
- **Known results.** Acquisition of some predictive information is generic and needs no design (K03, K29). A threshold for persistence exists in one designed machine, and just above it the finite machine is mostly empty (K09, K15). The manuscript states that it does not show spontaneous seeding (K13). The programme records that no structure has been shown to act ahead of a change.
- **Conjecture (ours).** Onset occurs where the threshold condition of Definition 4.2.4 holds for the first step above the baseline, and does not occur where it fails.

#### Localization

- **Definition.** Localisation share and concentration (section 3.14).
- **Formal question.** Do the share and the concentration rise over the run, and do they exceed what the passive medium alone would give? How do they depend on who can read a record, on the delay between a record and the commitment it informs, and on decay and upkeep?
- **Quantity that answers it.** $\Lambda_{\mathrm{loc}}(t)$ and the concentration, for structures alone and for structures together with their environmental records.
- **Known results.** In the programme's reaction-diffusion model the comparison between pulses and medium is unresolved (I001, X08), and the information that mattered to persistence was held in the number of pulses in a region (P26). Information that every consumer shares loses its value as it is used; information that one consumer has and the others lack keeps it (P22, for supplied predictors).
- **Conjecture (ours).** Information concentrates in bounded structures where, and because, the return to it can be kept by the structure that bears its cost. This is the first of three candidate reasons in leaf 2.3; the other two are stated there.

#### Directionality

- **Definition.** Advance of the frontier beyond the neutral null, with coexistence (section 3.15).
- **Formal question.** Does $I_{\mathrm{front}}$ advance by more than in a matched population in which the record affects nothing, while most structures remain near the baseline?
- **Quantity that answers it.** The excess advance of the frontier over the neutral null, with its uncertainty, and the fraction of structures near the baseline.
- **Known results.** A frontier rises with no advantage to capacity, and leaves the simplest forms in place (P24). A frontier can rise under an arms race while capture of the outside supply falls (K20, P16). The programme records directionality as not shown.
- **Conjecture (ours).** Where the premise holds for the structures at the frontier and a simple response already captures most of the return available to the rest, the excess is positive and coexistence holds.

#### Recurrence

- **Definition.** Successive gains with causal feedback (§3.11). The stronger opportunity claim is separate (§3.16).
- **Formal question.** Which later advances depend on surplus from an earlier advance? With reserves matched, did the earlier activity also improve the opportunity?
- **Quantities.** Count the links demonstrated. Measure the effect of retention on the next transition and the effect of environmental modification on the incremental net return, each against its own control.
- **Known results.** Depleting a shared, well-mixed supply erases the pattern used and saturates (P21 to P23). A consumer that responds with a lag leaves structure one step beyond its own reach, which gives one further step when what it passes on is not mixed (P25, P30). Consumption can open further niches without any information (KL08). In two optical calculations, using a forecast raised the marginal value of further information for a later user while lowering both users' returns, and the sign depended on geometry (K21).
- **Conjecture (ours).** Conjecture 4.2c, part (iv).

#### Compression and reach

- **Definition.** Predictive fraction $I_{\mathrm{pred}}/I_{\mathrm{mem}}$ and reach $L/B$ (section 3.17).
- **Formal question.** Do the predictive fraction and the reach rise over the run, for the typical unit and at the frontier? When does a step that raises reach also meet the threshold condition?
- **Quantity that answers it.** The two ratios as curves over time, with the target set, accuracy and deadline fixed in advance.
- **Known results.** Keeping only the relevant part of an observation minimises a bound on dissipation; that a system adopts this is assumed and not derived (KL02). Under one shared law of motion a record of $b$ bits (used only here) guarantees $2^{b} - 1$ future catch times; with an independent law at each horizon, six bits guarantee three (K26). Raising predictive information can lower reach (K27). The programme records that nothing shows dynamics that raise reach.
- **Conjecture (ours).** Where many targets share a regularity and the record has to be made before its use is known, steps that raise reach also meet the threshold condition (the candidate principle P13).

#### Limits

- **Definition.** The greatest sustainable level as a function of $\theta$, and the boundary of onset (section 3.18).
- **Formal question.** What is $\sup_t I_{\mathrm{front}}(t)$ as a function of the environment's structure, the available free energy, the costs and the accessibility of transitions? Where can record-holding first arise, and where can it not?
- **Quantity that answers it.** That supremum, and the boundary of the onset set, each as a function of $\theta$.
- **Known results.** K01, K02 (structure, without feedback); KL01, KL07 (one temperature); K32 (one task); K34(c) (in a nested sequence of sources, total upkeep equals replenished power, so a bounded supply caps the largest sustained type).
- **Conjecture.** None is offered. The lower boundary is recorded in the programme as open.

### 4.4 Extensions after existence

**Open questions.** For a fixed physical specification, size $N$ and finite observation protocol, write $p_{m,\delta}(\theta,N)=\Pr_{\theta,N}(A_{m,\delta})$. Specify which effects survive the controls. The following claims have different evidentiary requirements.

| | Question | Test |
| --- | --- | --- |
| C1 | High probability | For an independently specified physical class $\mathcal{C}$, can one bound $\inf_{\theta\in\mathcal{C}}p_{m,\delta}(\theta,N)\geq1-\varepsilon_N$? A limit $\varepsilon_N\to0$ requires a justified scaling of size, power and horizon. |
| C2 | Entry threshold | Does a baseline lose stability as supply, retention or losses change? State whether a finite seed is still required. Compare K09 and K15. |
| C3 | Stability | What prevents loss of an acquired level, and over what time? Distinguish a stable plateau from an advancing frontier. |
| C4 | Selection | Separate differential persistence from changes within a type (K07). An increase in the mean can occur with a fixed frontier. |
| C5 | Drift | Bound conditional gains, reversals and waiting times below a proposed ceiling. Reaching a level eventually and sustaining successive gains during fixed windows are different events. |
| C6 | Probability of histories | Derive the relative weights of progressing, stationary and declining histories from the transition rates and driving protocol. Positive entropy production alone leaves this ordering open. See Perunov, Marsland and England 2016 (not read in full). |
| C7 | Robustness | Test a physically motivated range of parameters and alternative implementations. Report exclusions and sensitivity to the initial ensemble, frontier fraction, observation windows and capture benchmarks. |

Use independently estimated physical parameters to predict successes and failures in cases withheld from the derivation. Boundaries for onset, maintenance and further growth can differ. A nonempty feasible set already answers the existence question in §4.1.

### 4.5 What is not claimed

From `programme/programme.md`, "What is not claimed", unchanged:

> - No principle of maximum entropy production is assumed. The hypothesis is that information opens free energy that would otherwise go unused. Prediction may increase throughput. Whether total entropy production increases depends on the boundary, the timescale and the fate of the captured work: at a fixed input, sending more work to a load lowers dissipation inside that boundary. What would make the rise more than permitted, “inevitable in some way”, has to be derived from the kinetics, and that derivation is the work of sections 1 and 3.
> - Predictors are not claimed to run more efficiently or less. Still and colleagues show that, under external driving, the part of a record which is not predictive sets a floor on wasted work. The programme uses that result (leaf 1.3). By itself it gives no direction for the change in total dissipation here.
> - Nothing is assumed without being declared: reproduction, heredity, variation, and whether a predictor was supplied or arose.

Also outside the claim, by the owner's second clarification: a derivation of how the capacity to hold a record first arises. It is a boundary to be located (sections 3.13 and 3.18).

### 4.6 A candidate explanation in three named claims

The holding claim supplies the observable. The access and financing tests ask whether one gain helps produce the next. Depletion is one proposed way in which the value of a further prediction might change. Treat it separately from opportunities created through changes to the environment or to other structures.

**Physical conjecture (the reviewer's).** Structures formed as free energy
dissipates can change the kinetic constraints on further dissipation. They
can open pathways that were inaccessible within a given time and material
budget. Some of the resulting flow can sustain those structures and enable
more complex ones. A simple catalyst could also open a pathway. The
programme studies the particular case in which a physical record of the
environment helps open it.

Any advantage must be derived from the dynamics. Rewarding bits, or
supplying a ladder of gates by hand, would assume the relationship to be
explained.

#### The requirement claim: what the environment requires

For source $i$, fix a reference supply, a time horizon, a load, and a set
of admissible devices $\mathcal{A}_i$ matched on every physical capability
other than what they hold. Let $P_i(a)$ be the mean gross useful power
device $a$ delivers and $I_a$ its predictive information before the event.
The access curve of section 3.8 and its inverse are

$$P_i^{\ast}(I) = \sup_{a \in \mathcal{A}_i,\ I_a \le I} P_i(a), \qquad I_i^{\ast}(P) = \inf\lbrace I \ge 0 : P_i^{\ast}(I) \ge P \rbrace .$$

Declare in advance a comparable attainable benchmark $P_i^{\circ}$ for each
source and set $c_i = I_i^{\ast}(P_i^{\circ})$, which is zero where
prediction is unnecessary. With remaining free energy $F_i(t)$,

$$w_i = \frac{F_i}{\sum_j F_j}, \qquad \mathcal{I}_{\mathrm{req}}(t) = \sum_i w_i\, c_i .$$

This is the mean requirement of the sources, weighted by what is left of
each. It is a property of the supply and needs no structure to exist.

**Derivation (the reviewer's; checked).** For independent stocks that are
not replenished, $F_i(t) = F_i(0)\,e^{-k_i t}$, and fixed $c_i$, write
$\bar{k} = \sum_i w_i k_i$. Then

$$\dot{w}_i = w_i(\bar{k} - k_i), \qquad \dot{\bar{k}} = -\mathrm{Var}_w(k) \le 0, \qquad \dot{\mathcal{I}}_{\mathrm{req}} = -\mathrm{Cov}_w(c, k).$$

What is left shifts toward the sources that deplete more slowly. Whether
those are the sources that require more prediction is an empirical
question: the requirement rises exactly when requirement and depletion
rate are negatively correlated across what remains. Example: stocks
$e^{-2t}$ and $e^{-t}$ with requirements of 0 and 1 bit give
$\mathcal{I}_{\mathrm{req}} = 1/(1+e^{-t})$, rising from half a bit toward
one with no reader present. With replenishment or changing requirements
the full change is measured directly.

Status: definition and derivation. That the covariance is negative in any
system of interest is a conjecture.

**Definition (stock in sources whose benchmarks exceed present capability).** When task, lead and device class are comparable, report

$$F_{\mathrm{out}}(t)=\sum_i F_i(t)\,\mathbf{1}[c_i>I_{\mathrm{front}}(t)] .$$

This counts the full stocks of sources whose specified output benchmarks exceed current capability. Partial capture can already occur. The work unlocked by one advance depends on the actual change in capture over the accessible interval. Re-evaluate source states as exploitation proceeds. For maintained flows report unused power by source and interval separately. Newly produced structure must be charged to the same external supply.

#### The holding claim: what physical structures hold

The held quantity in `TARGET.md` supplies the observable. Its rise can be scored independently of the access and feedback tests in §4.1. For the requirement test, include the best admissible simpler alternative. Fix the material and time budgets first, and report how the conclusion changes when either constraint is relaxed.

#### The driver claim: does the change in requirements drive the accumulation?

Show that the extra capture reaches supply that was previously untapped,
exceeds the incremental lifetime costs of construction, acquisition,
maintenance, use and reset, and returns in time to sustain or reproduce
the structures responsible: $\Delta W_{\mathrm{captured}} > \Delta C_{\mathrm{life}}$
in common energy units, each cost counted once. Redistribution and
reduced losses are tracked separately.

**Decisive comparison (the reviewer's).** Let $g_{sa}$ be the gain of the
frontier under rising ($s=1$) or flat ($s=0$) requirements, with the
return to prediction intact ($a=1$) or shuffled ($a=0$). Total supply,
exposure, variation and costs are matched, the shuffle preserves the
distribution of returns, and scoring is on a common task. The claim needs
an advance beyond the controls in the intact rising case and an
interaction

$$D = (g_{11} - g_{10}) - (g_{01} - g_{00})$$

above a margin fixed in advance. A precise estimate excluding a meaningful interaction weakens the requirement-based account even if the holding claim stands. Test the effect of retaining returns directly (§3.11). For the stronger claim in Conjecture 4.2c, also show that the earlier advance improved the next opportunity within the same external energy budget.

#### How the three claims map onto the five clauses of section 4.2

| Claim | Clauses of the owner's hypothesis it formalises |
| --- | --- |
| Requirement claim | The access constraint and the premise, as they change over time: the access curves $P_i^{\ast}$, and how depletion shifts what is left toward sources that need more |
| Holding claim | The observable rise in §4.1, assessed separately from its mechanism |
| Driver claim | The cost constraint, threshold and self-reinforcement. The interaction tests one proposed driver. The retention comparison tests the financing link. |

#### How each claim is scored for a model

Supported, contradicted, unresolved, or outside the model's scope.
Missing controls leave the holding claim's second verdict unresolved. A
missing energy ledger leaves the driver claim unresolved.

## 5. Correspondence table

Status is one of: **settled** (the literature has an agreed definition, and the source is given); **choice needed** (more than one defensible definition; see section 6); **none established** (the literature has no agreed definition; the formal object is this draft's or the programme's proposal).

| Owner's phrase | Formal object | Literature term | Source | Status |
| --- | --- | --- | --- | --- |
| dissipation of free energy | $T\,\dot{\Sigma}_t$ inside a declared boundary | Entropy production; dissipated work | Van den Broeck and Esposito 2015 (not read in full); Esposito and Van den Broeck 2011 (not read in full) | Settled. Whether every model must support it: choice 8 |
| driven kinetic thermodynamic system | A driven specification $\mathfrak{S}$ (section 2) | Open driven nonequilibrium system | Seifert 2012 (not read in full); Rao and Esposito 2016 (not read in full) | Settled, except "kinetic": choice 13 |
| supports encoding information about the environment in subsystems | States, retention and coupling of $S_t$; realised amount $I_{\mathrm{mem}}$ | Memory | Still et al. 2012 | Settled for the amount. What may be supplied: choice 10 |
| localized physical structures; subsystems; parts | Structures returned by a rule $\mathcal{G}$ fixed in advance; units | Subsystem; individual; Markov blanket | Horowitz and Esposito 2014 (not read in full); Krakauer et al. 2020 (not read in full) | Choice needed: choice 5 |
| the environment; the world around them; aspects of itself | $X_t$: everything outside the structure, split into exogenous and endogenous parts | Environment; signal | Still et al. 2012 (exogenous only) | Choice needed: choice 4 |
| predictive information | $I[S_t; Y_{t+\tau}]$ | Predictive information (state to future) | Still et al. 2012 | Settled as a definition. Target and lead are declared per result |
| encoded environmental information | $I_{\mathrm{mem}} = I[S_t; X_t]$ | Memory | Still et al. 2012 | Settled. Whether it or the previous row is the headline: choice 3 |
| increasingly extensive and accurate representations | Extensive: extent $L$. Accurate: $I_{\mathrm{pred}}$ for a given target | None for "representation" in this sense | K26, K27 | None established |
| progressive accumulation | Sustained advances in at least two successive steps in one history, with a separate comparison against controls | Nearest concepts include open-ended evolution and driven trends | Corominas-Murtra, Seoane and Solé 2018 (not read in full), McShea 1994 (not read in full) | Operational criterion in §§3.7 and 4.1 |
| the frontier; the maximum capacity | $I_{\mathrm{front}}(t)$, the greatest sustained level | None | Leaf 4.1 | None established |
| access to previously inaccessible free energy | $P^{\ast}_t(I') > P^{\ast}_t(I)$ for some $I' > I$ | Value of information; accessible free energy | Donaldson-Matasci, Bergstrom and Lachmann 2010 (not read in full); Parrondo 2023 (not read in full); Kolchinsky and Wolpert 2021 (not read in full) | Choice needed: what capture means, choice 9 |
| the return exceeds the physical costs of acquiring, maintaining and exercising that capability | $\operatorname{Net}_t(I') > \operatorname{Net}_t(I)$, repaid over the capability's lifetime | Thermodynamic cost of measurement and memory; self-financing | Still 2020; Parrondo 2023 (not read in full); K09 | Parts settled. The whole cost function $C(I)$: none established |
| consequential use | Lower persistence or capture when the relationship is broken, against a sham | Semantic information | Kolchinsky and Wolpert 2018 (not read in full) | Settled as a definition. Choice 7 |
| reciprocal relationship; reciprocal constraints | $C(I) \le J_{\mathrm{cap}} \le P^{\ast}_t(I)$ | None for the pair together | Section 4.2 | The parts are settled; the pairing is the hypothesis |
| autocatalytic feedback | Earlier predictive capability helps finance a further gain through extra capture | Positive feedback | §3.11 | Causal test proposed. Zero-state instability is a separate hypothesis. |
| the means | Reserve covers the build cost; capture covers the running cost | None | K16, P10 | None established |
| the opportunity | $\operatorname{Net}_t$ rises at the next level | Value of information | Section 3.8 | None established |
| Emergence | Onset relative to a passive baseline | Memory formation; seeding | `literature/map.md`; K13 | None established |
| Localization | Localisation share and concentration | Nearest: individuality | Krakauer et al. 2020 (not read in full) | None established |
| Directionality | Advance of $I_{\mathrm{front}}$ beyond the neutral null, with coexistence | Driven and passive trends | McShea 1994 (not read in full); P24 | Partly settled. The null is a choice (leaf 6.3 fixes it) |
| Recurrence | Successive advances linked through capture. Creation of a new opportunity is the stronger test. | None | Leaf 3.1 | Open |
| Compression | Information bottleneck; predictive fraction | Information bottleneck | Tishby, Pereira and Bialek 2000 (not read in full); Still 2020 | Settled |
| reach | $L/B$ | None | K26, K27 | None established. Choice 12 |
| Limits | $\sup_t I_{\mathrm{front}}$ as a function of $\theta$; the onset boundary | Bounds | K01, K02, KL01, KL07, K32 | Partly settled. "Accessibility of transitions": none established |
| permitted by the second law | Balanced energy and material flows with nonnegative mean total entropy production | Thermodynamic consistency | §2.2 | A necessary condition. The driven example in §4.1 requires positive mean production. |
| inevitable in some way | Stronger statements about probability and dynamical stability | None | §4.4 | Optional extensions |
| when the surrounding environment supports it | $\theta\in\Theta_{\mathrm{rec}}(\rho_0)$ for a declared preparation and horizon | Feasibility | §4.1 | Open |
| naturally; spontaneously | No rule refers to prediction; removing the observer changes nothing | Self-organisation | Leaf 0.2 | Settled within the programme |

## 6. Choices for the owner

These thirteen items distinguish the proposed criterion for the first result from choices of measurement and scope. Their adoption is subject to review.

**1. What is sufficient for the first result?**

A thermodynamically consistent finite example establishing the progression and causal feedback of §4.1 is sufficient. Determine the conditions permitting entry, continued operation and further advances, and derive bounds excluding each where possible. Distinguish a system that can sustain a capability from one that can reach it from the declared start. Likelihood across initial conditions, robustness across implementations and high-probability limits are separate questions (§4.4).

**2. How much growth counts?**

One sustained gain is a milestone. Use at least two successive gains in the same history for progression. Test the causal link between them separately (§4.1). Establishing a finite sequence leaves open the question of growth without a ceiling.

**3. Information about the environment's future, or any information about the environment?**

The fundamental question says "predictive information". Your first clarification says "encoded environmental information".

- (a) Only what bears on what the environment will do next.
- (b) Anything a structure holds about its environment, past and present included.

What follows: (b) is the larger number and the easier to show rising. (a) is what the hypothesis needs, because only information about what is coming can guide a structure to free energy. Suggestion: (a) as the headline, with (b) always reported beside it.

**4. What is a structure's "environment"?**

- (a) Only the outside supply, which the structure cannot change.
- (b) Everything outside the structure: the supply, the medium, other structures, and whatever it has itself altered.

Your shortest formulation ("aspects of itself") points to (b). What follows: with (a) the existing theory applies directly, but the process can never create its own next opportunity, because nothing it does changes what there is to predict. With (b) it can, but the known ceilings no longer apply, and a structure gets credit for "predicting" its own footprint unless that part is reported separately. Suggestion: (b), with the two parts reported separately.

**5. What counts as a "structure"?**

- (a) Fixed compartments, named before the run.
- (b) Patterns that form and dissolve, picked out by a rule fixed before the run.
- (c) Whatever division of the system scores highest on a measure of individuality.

What follows: (a) is the easiest to measure, but the structures cannot form or disappear. (b) matches your words, but the answer may depend on the rule, so more than one rule has to be tried. (c) risks choosing the division that gives the wanted answer. Suggestion: begin with (a) and move to (b); use (c) only as a check.

**6. Which number is the headline: the typical structure, the best sustained structure, or both? And does it count if the typical value rises only because poorer predictors die out?**

Use the sustained frontier and report the median alongside it. Separate gains attributable to the disappearance of low-scoring structures from changes in the capabilities actually present. Use the neutral control to assess the effects of variation.

**7. Does only information that is used count?**

- (a) All the predictive information a structure holds.
- (b) Only the part whose removal makes the structure capture less or last less long.

What follows: (a) is simpler to measure and lets "holding" and "using" be tested separately, but passive matter also holds some. (b) is closer to "make consequential use of", and needs an intervention for every measurement. Suggestion: (a) for the curve, (b) as a required second test.

A middle course now exists (section 3.6a): report beside the held amount how much of it shows in what the structure actually does. That needs no intervention. It shows that information is acted on; it does not show that acting on it helps the structure, which still needs (b).

**8. Must every model keep full energy accounts?**

"Dissipation", "cost" and "return" can be measured only in a model in which every process can also run backwards at some rate and every flow of energy is tracked. The current reaction-diffusion model is not of that kind.

- (a) Yes, every model.
- (b) No for showing that the curve rises; yes for any claim about cost, return or dissipation.

What follows: (a) slows the first demonstration, but every result then bears on the whole question. (b) is quicker, but a rising curve from such a model says nothing about free energy. Suggestion: (b), with the limitation stated on every result.

**9. What does "access to free energy" mean for a structure?**

At one temperature a system as a whole cannot give out more than its fuel supplies. For a part of it, "access" can mean:

- (a) passing free energy from a source to something that would not otherwise receive it;
- (b) keeping its own organisation going, away from equilibrium;
- (c) taking in more.

What follows: (b) is the only one available in a model with a single fuel and nothing driven uphill. (c) is the easiest to measure, but more intake is not more captured. The programme's decision D015 allows (a) and (b). Suggestion: (a) or (b), stated for each model; (c) reported but not counted.

**10. What may be put in by hand?**

Your first clarification starts from parts that can hold a record. It does not say whether they may also be given the ability to copy themselves, to vary and to be selected.

- (a) Record-holding only.
- (b) Copying and variation as well, each declared.

What follows: with (a) any improvement has to happen within a structure's own lifetime or pass through the environment; it is the claim closest to physics alone. With (b) natural selection is available, which makes a rise far easier to obtain and harder to credit to the hypothesis. Suggestion: allow (b), require each result to state what was supplied, and treat results under (a) as the stronger.

**11. Records kept outside the structure.**

A structure can leave marks in its surroundings and read them later.

- (a) Count only what is inside the structure.
- (b) Count inside and outside together.
- (c) Report both.

What follows: (a) undercounts structures that rely on outside records. (b) blurs what "localized" means. Suggestion: (c), which is already the programme's rule.

**12. How is "more of its environment" counted?**

"Predict more of its environment per unit of information" needs a way to say how much environment is predicted.

- (a) The number of distinct events, at different places or times, forecast to a set accuracy, from a list fixed in advance.
- (b) The span of space and time covered.

What follows: either way the list or the span is chosen by whoever sets up the measurement; no standard measure exists. Suggestion: (a).

**13. "Kinetic".**

In "driven kinetic thermodynamic system" this draft reads "kinetic" as "governed by the rates of physical processes". If you meant something more specific, for instance structures that exist only by being continually remade, the setting in section 2 should say so.

## Appendix A. Where this draft is unsure

Collected from the text.

1. **"Kinetic"** in the owner's phrase: the reading in section 3.2 is a guess.
2. **The entropy production formula for several reservoirs** (section 2.2) was not seen in the parts of the sources that were reached.
3. **Deterministic models.** How the observable carries over to rate-equation models is not stated (section 2.1).
4. **Units.** How to define a recurring kind of self-organised structure without the answer in view (section 3.4).
5. **Information flow for structures that exchange material.** The standard definition needs a bipartite partition (section 2.3).
6. **"Encoded environmental information" and "predictive information"**: whether the owner means one quantity (section 3.6).
7. **The frontier.** Sensitivity to the census window, the 1% cutoff and sparse occurrences of comparable types across histories (§§3.7 and 4.1).
8. **"Inaccessible" free energy**: whether the owner's sense is an instance of the constraint-based definition of Kolchinsky and Wolpert 2021 (not read in full) (section 3.8).
9. **Capture** as free energy held in a structure away from equilibrium has no general definition for spatial structures (`knowledge/Q0.1.md`, item 4).
10. **The lifetime form** of the owner's condition (section 3.9) and the split of cost into three parts are this draft's reading.
11. **The common-task curve** when the environment is partly made by the structures (section 4.1).
12. **Survivorship.** Whether a rise from differential survival counts as accumulation (section 4.1).
15. **Accessibility of transitions.** The entry and exit times in §4.1 require a physical definition of the active regime and an observation horizon in each system.
14. **Reach.** No principled measure of an amount of environment (section 3.17).
15. **Accessibility of transitions** has no settled formalisation (section 3.18).
16. **A Lyapunov function for driven systems**: none known to this draft (section 4.4, C3).
17. **Typicality.** Whether the weights of physical histories can yield a useful bound on the probability of progression (§4.4, C6).
18. **K09's reinvestment law** is named in the ledger and not written out there; the manuscript was not opened (section 4.2).
19. **K31**: the ledger says both parts are standard and still owe a check against the literature. Section 4.2 gives one supporting source for part (a) only.
20. **The cost of maintaining a record** has no general lower bound known to the programme (section 4.2).
21. **Reading levels.** Most sources were read through a tool's account of part of their text. The 2015 review by Parrondo, Horowitz and Sagawa was not read; a 2023 text by Parrondo with the same title was used in its place. Details are in the sources file.

Terms for which the literature, as far as this draft found, has **no settled definition**: structure or individual in a self-organising system; progressive accumulation of information held about an environment; the frontier; the means; the opportunity; emergence; localisation of information; recurrence; reach; inevitability; accessibility of transitions.

## Appendix B. Where the programme documents and the owner's words differ

The owner's words are followed in this draft. None of these was changed in the programme documents.

| # | Owner's words | Programme document | Handling here |
| --- | --- | --- | --- |
| 1 | "predicting increasingly extensive aspects of itself" (shortest formulation) | The observable is defined against a structure's "environment"; the programme does not say that this environment is mostly the rest of the same system | Section 2.3 and choice 4 |
| 2 | "rising quantities of encoded environmental information" (first clarification) | "The one thing to show" is read as a rise in predictive information | Section 3.6 and choice 3 |
| 3 | "can increase naturally"; "rising quantities" | Progressive accumulation is defined as a rise "beyond what the controls and variation alone would produce" | The controls are kept as part of the test (section 4.1) and are marked as the programme's addition |
| 4 | "driven kinetic thermodynamic system" | "Driven nonequilibrium system" | Section 3.2 and choice 13 |
| 5 | "make consequential use of" | "Consequential use: the part of that information which causally contributes to the structure's continued existence" | Section 3.10 allows capture as well as persistence as the outcome |
| 6 | "increasingly extensive and accurate representations" | Three quantities: capacity, predictive information, extent. "Accurate" has no quantity of its own | Section 5 reads "accurate" as predictive information about a given target |
| 7 | "the physical costs of acquiring, maintaining and exercising that capability" (three) | Leaf 1.3 lists four parts: acquiring, holding, carrying what is not predictive, using by a deadline | Section 3.9 uses the owner's three; carrying what is not predictive is placed under maintaining |
| 8 | "the accessibility of transitions" (Limits) | Section 5 of the programme lists structure and causal access, time, power, transport and heat, and the boundary of memory; transitions appear only as "an unaffordable transition" | Section 3.18 gives it a row of its own and marks it unsure |
| 9 | The owner's statement has no summary line | `FUNDAMENTAL-QUESTION.md` carries, above the line, a two-sentence summary beginning "So: the claim is about accumulation in a system whose parts can encode" | Not quoted as the owner's words in section 0 |
