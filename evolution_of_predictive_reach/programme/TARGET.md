# Conditions for recurrent accumulation of predictive information

**Draft for review · Astra** · [Governing question](FUNDAMENTAL-QUESTION.md) · [Formal reference](FORMAL-STATEMENT.md)

> Under what conditions does the dissipation of free energy give rise to the progressive accumulation of predictive information within localized physical structures?

We first ask whether predictive information can accumulate as free energy dissipates. To test the proposed mechanism, we seek one thermodynamically consistent system in which a gain in predictive information opens access to additional free energy and part of the resulting surplus helps produce a further gain. A finite example would establish feasibility. We can then derive the limits on this feedback and study its dynamics.

## 1. Existence — can the feedback operate?

Specify the initial preparation, reservoirs, interactions, rates and observation time independently of the information score. Balance energy and material flows and verify positive mean total entropy production including the reservoirs. Declare any supplied capacity for storage, copying, variation or selection. Removing the observer must leave the dynamics unchanged. Successive opportunities must arise from those dynamics.

Measure how much a present physical record $R_t^u$ tells us about a specified future environmental outcome $Y_{t+\tau}^u$ at fixed lead $\tau>0$.

$$
I_u(t)=I(R_t^u;Y_{t+\tau}^u)\quad\text{bits}.
$$

Fix the boundary, target, lead and comparable types in advance. Estimate type scores on held-out histories. At each census take the highest threshold met or exceeded by at least 1% of eligible structures. The lowest such level in window $W$ is the sustained frontier $M_\omega(W)$ in history $\omega$. Report the median alongside it.

Predeclare successive windows $W_0,\ldots,W_m$ after initial relaxation and a margin $\delta>0$. One advance is a milestone. Finite progression requires at least two sustained advances in the same history.

$$
A_{m,\delta}=\left\{\omega:\min_{1\le j\le m}\big[M_\omega(W_j)-M_\omega(W_{j-1})\big]\ge\delta\right\},\quad m\ge2.
$$

**Autocatalytic feedback** requires a causal link. The additional work must exceed the incremental lifetime cost ($\Delta W_{\mathrm{captured}}>\Delta C_{\mathrm{life}}$). Show that the surplus arrives in time and that retaining it promotes the next advance. Two independently profitable steps leave this link open.

For a declared preparation, let $\Theta_{\mathrm{rec}}$ be the set of physical specifications that admit this progression with positive probability and satisfy the controls and causal tests in §4.1. The existence conjecture is

$$
\Theta_{\mathrm{rec}}\ne\varnothing.
$$

The process may be rare. A single favourable fluctuation cannot establish the causal link. If the system starts with a supplied seed, the result applies to that preparation.

## 2. Characterisation — which conditions permit or exclude it?

Derive sufficient conditions and necessary constraints on the feasible set.

$$
\Theta_{\mathrm{suff}}\subseteq\Theta_{\mathrm{rec}}\subseteq\Theta_{\mathrm{nec}}.
$$

Bound the roles of supply, environmental structure, construction cost, upkeep and transition rates. A source may support an existing structure while providing too little usable energy to build it by a deadline. Derive entry and maintenance conditions separately.

## 3. Dynamics — what happens within those bounds?

Define the active regime in physical terms. At fixed parameters $\theta$, measure time to entry from a preparation $\rho_0$ outside the regime and time to exit from a preparation $\rho_{\mathrm{active}}$ inside it.

$$
p_{\mathrm{entry}}(t)=\Pr_{\theta,\rho_0}(T_{\mathrm{entry}}\le t),\qquad
p_{\mathrm{persist}}(t)=\Pr_{\theta,\rho_{\mathrm{active}}}(T_{\mathrm{exit}}>t).
$$

Measure waiting times between advances, acceleration, reversals, termination and the sustainable ceiling. Test whether earlier exploitation also makes a further prediction more valuable. High probability, robustness across systems and unbounded growth are separate questions.

## How to assess a model

Reproduce the published result first. Score the rise, the need for prediction at a specified power output and the feedback separately. Test each gain against an unchanged response rule and a matched control where predictive success has no effect on persistence. Use both the native environment and a common reference task, with uncertainty. Measure internal records, external traces and their joint information separately to avoid double counting. Test predictive reach as the extent forecast per retained bit at a fixed accuracy and deadline. See §§3.7, 3.11, 4.1 and 4.6 of the reference for tests and scoring.
