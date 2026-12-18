# the evolution of predictive reach

*research plan for jared lockhart · 17 december 2026 · [discussion index](#origins-work-and-investment) · [reference index](https://chatgpt.com/library?file_id=libfile_fde3_f-8319e8549ef88191a510d3d4a39b811e_b74174a332f481918b99b71171c94189&account_id=personal)*

### the general thesis

the accumulation of environmental predictive information may be understood as a recurrent thermodynamic process in which the capacity to access free energy constrains the development of informational complexity, and informational complexity reciprocally constrains the capacity to access free energy.

where additional predictive information permits access to previously inaccessible free energy sufficient to finance its acquisition and maintenance, these reciprocal constraints permit an autocatalytic process of development. part of the return earned by an existing predictive capability can increase the probability that a more capable one develops.

successive limits arise as the opportunities accessible to existing capabilities are exhausted. further expansion may then require a representation of the environment that distinguishes more possibilities, anticipates them earlier or applies across a wider range of conditions.

the extent of this process depends on the structure and supply of environmental free energy, the physical costs of information processing, and the accessibility of transitions between successive capabilities.

### the problem of recurrence

**the central theoretical challenge is to derive the recurrence itself.** a profitable use of prediction may exhaust the very opportunity that rewarded it. in which classes of physical environments do the dynamics of the environment and the activity of its inhabitants repeatedly make further prediction worth its cost?

where predictive abilities are heritable and access to work limits reproduction, we hypothesize that competition repeatedly favours the lineages able to exploit these opportunities. the greatest predictive capability sustained in the population can then rise while the typical individual stays simple. a stronger conjecture concerns *predictive reach*, the extent of the environment that can be predicted per bit retained. why should the regularities that make extensive prediction economical also govern access to free energy?

### scope

if these relationships recur across different physical implementations, genetic adaptation, nervous systems, technological civilizations and subsequent forms of organization become possible realizations of the same process. the task is to establish when it begins, why it continues and what sets its limits.

**contents**

[accessible power](#the-dependence-of-power-on-prediction) · [entry](#how-can-prediction-pay-for-further-prediction) · [recurrence](#why-would-the-opportunity-recur) · [reach](#why-should-each-bit-predict-more) · [limits](#what-determines-the-course-of-development) · [theory](#when-information-is-necessary) · [neighbours](#what-the-existing-work-leaves-open) · [evidence](#what-has-been-measured-in-living-systems) · [order of inquiry](#an-order-of-inquiry) · [predictions](#what-would-distinguish-the-hypothesis) · [studies](#can-prediction-finance-its-own-improvement) · [discussion index](#origins-work-and-investment)

## the dependence of power on prediction

**given a physical environment, how much of its available free energy is accessible to a system of a given predictive capacity?**

fix the boundary, the means of sensing and acting, the decision interval and the competing population. let $Y$ denote the external conditions that determine the return and $M$ the physical record at the time of commitment. for this comparison the action cannot change $Y$.

for an environment $\mathcal E$, the gross power accessible with at most $I$ predictive bits per decision is bounded by

$$
P^*_{\mathcal E}(I)=\sup_{\pi\,:\,I_\pi(M;Y)\le I}\,\overline P_{\mathrm{captured}}(\pi).
$$

the supremum ranges over causal strategies $\pi$ with the same physical capabilities. $I_\pi(M;Y)$ measures how much the record reduces uncertainty about $Y$ on average. count all predictive channels, including timing. if an observation is supplied free, condition the information measure and the baseline on it.

| quantity | interpretation |
| --- | --- |
| $P_{\mathrm{available}}$ | **total supply** · free energy supplied per unit time, relative to a common reference environment. |
| $P^*(0)$ | **access without prediction** · the greatest power accessible without retaining predictive information. |
| $P^*(I)$ | **access at a given capacity** · the greatest power accessible with at most $I$ predictive bits. |
| $P^*(\infty)$ | **limit of prediction** · the power accessible as the information budget becomes unrestricted, all other constraints fixed. |

for a sustained supply with no drawdown of reserves, counting each external input once, these quantities satisfy

$$
P^*(0)\le P^*(I)\le P^*(\infty)\le P_{\mathrm{available}}.
$$

### what the differences measure

$P^*(\infty)-P^*(0)$ is the entire gain in gross access that prediction could confer under these constraints. $P^*(\infty)-P^*(I)$ is the gain still possible by relaxing the present information budget. $P_{\mathrm{available}}-P^*(\infty)$ remains inaccessible even if the information budget is relaxed without limit.

two environments with equal supply can differ in how much work requires a forecast. bacterial chemotaxis offers a measured comparison between information and performance. page 24 shows what remains to be measured to express that relationship in watts.

*project*  [information and work](https://chatgpt.com/library?file_id=libfile_fde3_f-caca4d5d7f8c8191a9affb6efc436c5e_b74174a332f481918b99b71171c94189&account_id=personal) · [predictive reach](https://chatgpt.com/library?file_id=libfile_fde3_f-0527e044fc9481918ae5b06ec5a1da51_b74174a332f481918b99b71171c94189&account_id=personal)

*literature*  [boyd (2017)](https://doi.org/10.1007/s10955-017-1776-0) · [still (2020)](https://doi.org/10.1103/PhysRevLett.124.050601) · [moffett (2022)](https://doi.org/10.1103/PhysRevE.105.014403) · [mattingly (2021)](https://doi.org/10.1038/s41567-021-01380-3)

## how can prediction pay for further prediction?

a steady source can sustain a system with little use for prediction. even a fluctuating source may be fully accessible if the system can react in time. the same supply can have a very different effect on a system that must act in advance.

consider two places where a resource may appear. if moving between them takes longer than the resource lasts, a mobile collector can gain by anticipating where to go. keeping a collector at each place might achieve the same result. whether prediction is necessary depends in part on what it costs to dispense with it.

### the reciprocal relationship

for a given return, we can ask how much information a system must acquire to obtain it. we can also ask how much predictive organization the system could maintain out of the proceeds. the first question concerns the structure of the opportunity. the second concerns the physical cost of a representation and the share of the return available to sustain it.

**the conditions that make knowledge valuable can be quite different from the conditions that allow knowledge to accumulate.** a forecast might secure a large return for a system unable to preserve what it learned. an inherited capacity might persist for many generations in surroundings that reward no further improvement.

### the beginning of the process

what changes when the two conditions coincide? suppose a difference in predictive ability gives its bearer a greater chance to persist, reproduce or transfer that ability. a population can then accumulate the designs that made the difference. if some of the gain also pays for changes that were previously unaffordable, the present ability affects which successors can come into existence.

this is the proposed sense in which prediction can become autocatalytic. its use would have to increase the rate or probability of developing further predictive capability. the first correlation, its first profitable use and the first improvement financed by that use could be widely separated events.

**under what conditions does a driven system generate an arrangement that can make those events depend on one another?** a theory of entry must explain how often the necessary components arise together, given that their joint benefit may be unavailable to any one of them alone.

*related sections*  [necessity](#when-information-is-necessary) · [self-financing](#the-reciprocal-constraint) · [viability](#the-two-limits-on-a-viable-system) · [origins](#the-conditions-for-entry)

## why would the opportunity recur?

suppose a population can already make the forecast that earns the available return. it can devote the proceeds to more collectors, more copies of itself or a more accurate forecast. if every resource depends on the same distinction and the forecast is already reliable, there may be little reason to improve it. even perfect reinvestment can reproduce the same capability indefinitely.

### what exploitation leaves behind

competition changes the comparison. where the easiest opportunities are heavily used, the value of repeating an established strategy can decline relative to the value of reaching what remains. the crucial property of the remaining supply is whether a new distinction about the environment permits access to it. competition alone can exhaust every alternative.

one possibility is that a common physical regularity governs events across many distances or times. each improvement in the precision of a present observation could make a further range of events predictable while there is still time to act. whether those events supply enough work, and whether a simpler response could secure it, can then be investigated from the same physical process.

a second possibility is that organisms change what their successors have to predict. their activities can concentrate a resource, alter its timing or create a dependence between events that were previously unrelated. a population can thereby become part of the environment that another population must learn. the work still comes from the external supply. what changes is the information required to gain access to it.

### the object of a theory of recurrence

**present knowledge can change both the means of acquiring further knowledge and the circumstances in which acquiring it would pay.** either effect can occur without the other. they may benefit different systems, and they may have opposite signs.

the question is how exploiting an environment changes the relationship between prediction and accessible power for the systems that follow. does it leave a further profitable distinction within reach of the capabilities it helped produce? can the same physical process keep doing so?

the strongest version of the hypothesis would identify properties of the initial environment and the dynamics of exploitation that make such sequences likely. specifying in advance that each successive source requires a more capable predictor would assume the very regularity we want to explain.

*related sections*  [recurrence](#deriving-recurrence) · [two feedbacks](#the-two-forms-of-autocatalysis) · [advantages](#what-selects-for-greater-complexity) · [direction](#the-direction-of-evolutionary-change)

## why should each bit predict more?

an additional fact about a single valuable event can pay for itself even if it lowers the average number of events predicted per bit. for reach to rise, each added bit must extend prediction further than the existing bits do on average. why would the most rewarding opportunities meet this stronger condition?

### the connection between regularity and value

a record of the tide might predict when one feeding ground will open. the same record could tell its bearer which other areas will become accessible, when a route home will close and when an otherwise safe place will flood. several separate records could answer the same questions. a representation of their common cause can be cheaper to retain, revise and apply to an unfamiliar situation.

the advantage becomes particularly clear when the representation must be acquired before the next use is known. a specialized record can be cheaper for any particular use. a common representation may be cheaper across all the uses for which the system must be prepared. the distribution of future demands then helps determine which environmental regularities a system will come to represent.

**the central conjecture about reach is that the regularities that allow a short description of many events also govern many opportunities to do work.** when one system benefits from many applications, it can recover the cost of learning the regularity many times. where the sources of work depend on unrelated details, additional knowledge may remain profitable while its reach declines.

### why the maximum could move

a small fraction of a population may encounter enough different uses to justify maintaining a more general representation. simpler specialists can remain numerous. the predicted tendency concerns the greatest reach that some system can sustain, relative to what comparable variation and population growth would produce on their own.

this also suggests how knowledge can extend beyond the circumstances that selected for it. a rule worth learning for local use can have implications in places the system will never visit.

how much of the structure of a larger world will different parts of it come to represent in common? convergence on the same distinctions across widely different uses would give the idea of a world forming compressed representations of itself a physical meaning we can test.

*related sections*  [measurement](#what-would-have-to-increase) · [compression](#why-a-part-can-represent-a-larger-whole) · [boundaries](#a-boundary-a-model-and-a-prediction) · [reuse](#when-generality-has-a-selective-advantage)

## what determines the course of development?

**the first step, each subsequent transition and the last attainable step can all be posed as a question about the same relationship.** given the capabilities that have developed so far, what can they earn, and which changes in capability can that return bring within reach before the opportunity disappears?

### when a stage ends

a successful organization can spread until the supply it can use supports little further growth. expansion may then require a capacity that the existing organization cannot acquire incrementally. a faster way of revising a prediction, a new means of coordinating action or a way of sharing a discovery across generations could make a previously inaccessible return attainable.

this gives a possible physical meaning to a stage of development. a limit emerges from the way a system obtains and uses work. a transition changes the conditions that imposed the limit. the existence, order and duration of stages should follow from these constraints. an improvement in chemistry or construction alone could sometimes achieve the change.

a successor may pay for its replacement and still cost more to build than any predecessor can spare. the reverse change can become equally difficult once other functions depend on the new capability. the same dependence can therefore delay an advance and help preserve it. an interruption lasting generations could end with a single change that makes the transition affordable.

### what remains possible in principle?

the most capable system an environment could sustain, the most capable one that could develop from a particular beginning and the one likely to appear in the time available can be very different. this distinction applies to the first self-maintaining predictor as directly as it does to the possible development of an intelligence on another world.

at the physical extreme, the capacity to store a message, to recover it in time and to use it to predict an external future impose different demands. a limit on entropy alone cannot tell us how extensively a part of the world can come to know the rest. continued expansion also requires that new opportunities remain accessible and that usable gradients persist long enough to exploit them.

the larger aim is to identify which differences between histories reflect their particular origins and which follow from common constraints on access, representation and change. **how far can we predict the development of systems in a given environment before we know what those systems will be made of?**

*related sections*  [transitions](#what-constitutes-a-stage-of-development) · [ceilings](#which-ceilings-are-fundamental) · [density](#density-recovery-and-representation) · [intelligence](#the-prevalence-and-limits-of-intelligence)

---

*theoretical development*

## when information is necessary

a gradient can dissipate without any useful work being captured. a steady gradient can also support work extraction by a system with no memory of past fluctuations. a requirement for prediction must therefore be derived from the conditions under which a particular return can be obtained.

### the minimum information required for a return

the inverse of the accessibility relation gives a precise version of the necessity claim. for a target power $p$, define

$$
I_{\min}(p)=\inf\{I:P^*_{\mathcal E}(I)\ge p\}.
$$

if this lower bound exceeds the information available to a system, no admissible strategy can deliver that return. to establish necessity, the comparison must include the best simpler strategy, allowing for continuous readiness, direct reaction and alternative means of capture wherever feasible.

### when correlations supply the work

for a cyclic device in a single bath at temperature $T$, with unchanged marginal free energies, no endpoint interaction energy and no other work source, the decrease in correlation free energy bounds the mean work per extraction.

$$
\langle W_{\mathrm{out}}\rangle\le k_{\mathrm B}T\ln 2\,\Delta I_{\mathrm{consumed}}.
$$

with additive endpoint energies the joint free energy exceeds the sum of marginal free energies by $k_{\mathrm B}T\ln 2$ times the mutual information in bits. preparing those correlations belongs in the full work account.

### when a cue gives access to a separate source

let $A$ be an action chosen from the record alone, with independent randomization allowed. for a fixed state distribution, action set and payoff function $u$, rate–distortion theory gives the minimum information required to earn an expected return of at least $g$.

$$
I(M;Y)\ge I(A;Y)\ge \inf_{q(a\mid y)\,:\,\mathbb E_q[u(Y,A)]\ge g} I_q(A;Y).
$$

an action cannot convey more information about the future than the record it uses. exceeding the best uninformed payoff requires positive information. a noisy cue can make the target unattainable.

here one bit can determine access to a macroscopic fuel supply. the source sets the energy scale. the conversion to reproductive advantage requires a separate growth model. in kelly’s ideal betting problem the increase in optimal expected logarithmic growth equals the information provided by the cue, in matching units.

*project*  [information and work](https://chatgpt.com/library?file_id=libfile_fde3_f-caca4d5d7f8c8191a9affb6efc436c5e_b74174a332f481918b99b71171c94189&account_id=personal)

*literature*  [parrondo (2015)](https://doi.org/10.1038/nphys3230) · [shannon (1959)](https://cir.nii.ac.jp/crid/1570572700678969856?lang=en) · [kelly (1956)](https://doi.org/10.1002/j.1538-7305.1956.tb03809.x) · [moffett (2022)](https://doi.org/10.1103/PhysRevE.105.014403)

## the reciprocal constraint

**how much predictive capacity can be sustained by the power a system can capture?** the inverse curve gives the information required to earn a return. the amount that return can support depends on costs and retention.

let $C(\pi)$ include continuing expenditure on sensing, memory, computation, action, repair and replacement. a design is energetically sustainable only if the power it retains covers those costs. at an exact predictive level $i$, the relevant surplus is

$$
N_{\mathcal E}(i)=\sup_{\pi\,:\,I_\pi(M;Y)=i}\big[\overline P_{\mathrm{retained}}(\pi)-C(\pi)\big].
$$

retained power here is the share under the system’s control before the listed expenditures. a negative optimum excludes sustained operation at that level. the strategy that captures the most power may also be expensive. maximum capture and minimum cost have to be achievable by the same design before their difference can be claimed as a surplus.

### the condition for self-financing

the original manuscript isolates a stronger relationship. a predictive capability can return enough usable work over its lifetime to construct more of that capability than is lost. in the linear regime of the july model, let $\alpha$ be usable power per unit of predictive organization, $\ell$ the work needed to construct one unit, $\lambda$ its loss rate and $\eta$ the fraction reinvested. a small positive seed grows when

$$
\frac{\eta\alpha}{\ell\lambda}>1.
$$

the ratio compares what a unit finances during its lifetime with its own replacement cost. the manuscript realizes this feedback by converting a share of the dissipation saved at fixed memory into further predictive organization. the conversion mechanism is an additional physical assumption. at exactly zero predictive organization the model produces no return to reinvest. the same equation therefore permits amplification and leaves the origin of the seed unexplained.

### selection and construction

in a population of lineages with trait $q$ and growth rate $r$, in the absence of transmission bias, the change in the mean equals the covariance of $q$ with $r$ plus the mean change within lineages. success can spread an existing design even as individuals lose predictive components. more copies also mean more trials. financing a change that no predecessor could otherwise afford expands which trials are possible. the inherited feature can be the capacity to acquire a record, even when the record itself must be learned anew.

*project*  [july manuscript](https://chatgpt.com/library?file_id=libfile_fde3_f-f0b7c8a674588191897e70e52b8f725e_b74174a332f481918b99b71171c94189&account_id=personal) · [reinvestment checks](https://chatgpt.com/library?file_id=libfile_fde3_f-9019b03c39148191a67e46eaccaada4e_b74174a332f481918b99b71171c94189&account_id=personal)

*literature*  [still (2012)](https://doi.org/10.1103/PhysRevLett.109.120604) · [price (1970)](https://doi.org/10.1038/227520a0) · [england (2013)](https://doi.org/10.1063/1.4818538)

## the two limits on a viable system

the reciprocity in the general thesis is easy to miss if we describe an environment by a single maximum power or a system by a single level of complexity. **power limits the prediction that can be sustained, while prediction limits the power that can be obtained. both inequalities must hold for the same system.**

### the region of physical possibility

let $P_{\max}(i)$ denote the gross power bound $P^*_{\mathcal E}(i)$ for the given environment and physical capabilities. let $I_{\max}(p)$ be the greatest predictive information that could be sustained with gross power budget $p$, allowing for the costs of retention and use. use the same time interval, task and accounting boundary for both.

$$
p\le P_{\max}(i),\qquad i\le I_{\max}(p).
$$

the intersection gives an outer bound on viable combinations. it can include points for which the most effective collector and the least expensive predictor are incompatible. the joint design test on the preceding page is stricter. in general, the two bounds describe different physical processes.

an improvement in representation can move both limits. it can make a resource accessible and reduce the power needed to make a given set of predictions. additional power can also move the first limit by financing a new sensor or means of acting. record that change in physical capabilities before attributing the gain to prediction.

the shape of these two limits matters even at equal total supply. a large increase in accessible power at high $i$ can remain irrelevant if every increase at lower $i$ falls short of its cost. concentrating the same power at intermediate requirements could make the higher capability attainable.

### the region accessible from a particular beginning

an assembled system might function indefinitely at a point in this region that no predecessor could reach. the relevant upper limit for a history is the highest sustainable capability connected to its initial state by attainable changes, including any temporary subsidy or reserve.

this gives a common formulation of entry, progression and termination. entry concerns the first feasible change that makes further predictive development more likely. progression concerns whether that property recurs along an accessible path. termination concerns which constraint rules out the next change and whether the system itself can relax it.

*project*  [july manuscript](https://chatgpt.com/library?file_id=libfile_fde3_f-f0b7c8a674588191897e70e52b8f725e_b74174a332f481918b99b71171c94189&account_id=personal) · [information and work](https://chatgpt.com/library?file_id=libfile_fde3_f-caca4d5d7f8c8191a9affb6efc436c5e_b74174a332f481918b99b71171c94189&account_id=personal) · [predictive reach](https://chatgpt.com/library?file_id=libfile_fde3_f-0527e044fc9481918ae5b06ec5a1da51_b74174a332f481918b99b71171c94189&account_id=personal)

*literature*  [lan (2012)](https://doi.org/10.1038/nphys2276) · [wolpert (2019)](https://doi.org/10.1088/1751-8121/ab0850) · [lloyd (2000)](https://doi.org/10.1038/35023282)

## the conditions for entry

there is no general minimum informational complexity required for a system to reach maximum entropy. arbitrarily many independent, energetically equivalent binary degrees of freedom can approach their uniform equilibrium by thermal mixing alone.

### the implication runs in the other direction

a system that predicts its surroundings must participate in a joint statistical structure. let $X$ be the present external state, $M$ a record and $Y$ a future condition. suppose $X$ accounts for all dependence of $Y$ on $M$. for finite alphabets of sizes $d_M,d_X$ with every pair allowed,

$$
\log_2(d_Md_X)-H(M,X)\ \ge\ I(M;X)\ \ge\ I(M;Y).
$$

the joint entropy must fall short of the unconstrained maximum by at least the predictive information held. either marginal can remain maximally uncertain. the relation specifies structure required by prediction. the energetic cost of maintaining that structure depends on the interactions and physical implementation.

### from a physical correlation to cumulative change

an ordinary thermal switch driven by a persistent signal can carry information about the future for arbitrarily weak positive coupling at any finite delay in our model. carrying a correlation can precede having a use for it. an older process may have paid for the physical trace long before anticipation was valuable. the threshold for a profitable use can be quite different from the threshold for any prediction at all.

a cumulative evolutionary account additionally requires a means of persistence, a source of heritable variation and a return that affects which variants persist. catalytic closure is a candidate for the first condition. a network that restores the same composition after every disturbance can maintain itself while transmitting very little variation.

an initial state can affect whether a finite population ever escapes extinction. such dependence on preparation is another meaning of memory. it can change the chance of observing a predictor without giving any individual information about an environmental future.

### the origin problem

a capability that pays for its replacement once present can remain absent indefinitely. the first working arrangement must be financed by a prior process, a reserve, or components that already serve another function. the question is which classes of driven systems generate such precursors often enough for profitable prediction to become established before the opportunity disappears.

*project*  [predictive reach](https://chatgpt.com/library?file_id=libfile_fde3_f-0527e044fc9481918ae5b06ec5a1da51_b74174a332f481918b99b71171c94189&account_id=personal)

*literature*  [kauffman (1986)](https://doi.org/10.1016/S0022-5193(86)80047-9) · [eigen (1971)](https://doi.org/10.1007/BF00623322) · [vasas (2010)](https://doi.org/10.1073/pnas.0912628107) · [barato (2013)](https://doi.org/10.1103/PhysRevE.87.042104) · [chhajed (2026)](https://doi.org/10.1103/jcby-h3pw)

## deriving recurrence

**why should the conditions that once made additional prediction profitable arise again after a system has exploited them?** the ladder supplies a sequence of requirements. the problem is to explain how such a sequence arises.

### the restriction imposed by a fixed task

hold the distribution of environmental states, available actions and payoffs fixed. when strategies can be mixed freely and the budget is mutual information, optimal expected payoff is concave in that budget. a mixture can always attain the average payoff of its components using at most their average information.

a single task can reward many successive improvements. with convex costs, once the marginal net return becomes nonpositive, increasing the information budget alone cannot make it positive again. renewed profitability requires some change in the problem or a failure of these assumptions.

the stretched string over our harvest curves gives the corresponding optimum for mixtures of fixed observation windows at a given average depth. a physical system restricted to a single window may face jumps in performance. the distinction can determine whether intermediate forms are viable.

### two possible origins of a sequence

a **common physical regularity** can generate many distinct opportunities without a separate rule for each one. in the constant-velocity model, the same law of motion makes progressively more distant events predictable as the precision of one observation improves. the sequence of information requirements follows from the growth of forecast error. the supply and value of occasions to act are still given.

alternatively, **exploitation can alter the requirements of subsequent access**. activity changes which gradients remain, when they occur and which regularities predict them. the next profitable distinction can then depend on the preceding population’s behaviour.

### what a static power curve leaves out

two environments could have identical initial accessibility curves. in one, the simplest consumer depletes the common resource from which a more capable consumer would also have to earn its return. in the other, the additional opportunities remain intact. the same initial relationship between power and prediction then permits different histories.

the dynamic question is how realizing a return today changes the curve of returns available tomorrow. if $\mathcal E'$ is the environment left by exploitation, we seek the physical process that determines the transformation $P^*_{\mathcal E}(I)\longrightarrow P^*_{\mathcal E'}(I)$.

*project*  [priced ladder](https://chatgpt.com/library?file_id=libfile_fde3_f-57aa47032aa08191b0ed8cd1e4e40e3d_b74174a332f481918b99b71171c94189&account_id=personal) · [information and work](https://chatgpt.com/library?file_id=libfile_fde3_f-caca4d5d7f8c8191a9affb6efc436c5e_b74174a332f481918b99b71171c94189&account_id=personal) · [predictive reach](https://chatgpt.com/library?file_id=libfile_fde3_f-0527e044fc9481918ae5b06ec5a1da51_b74174a332f481918b99b71171c94189&account_id=personal)

*literature*  [shannon (1959)](https://cir.nii.ac.jp/crid/1570572700678969856?lang=en) · [marzen (2016)](https://doi.org/10.1007/s10955-016-1520-1)

## the two forms of autocatalysis

a return can increase the resources available to construct another predictive capability. exploitation can also change the environment so that the next capability becomes more valuable. **the first feedback changes what a system can afford. the second changes what is worth acquiring.**

### the ecological condition

for two fixed information budgets $I_1>I_0$, define the gross advantage of the larger budget in environment $\mathcal E$ by

$$
D(\mathcal E)=P^*_{\mathcal E}(I_1)-P^*_{\mathcal E}(I_0).
$$

niche construction describes how organisms change selection. here we ask whether their activity raises the advantage of a specific forecast. compare the modified environment with a control matched for external supply, physical capabilities and decision times. ecological amplification of this advantage requires

$$
D(\mathcal E_{\mathrm{modified}})>D(\mathcal E_{\mathrm{control}}).
$$

in a smooth model where $Q$ measures earlier predictive activity, the corresponding local test is $\partial_Q(\partial_I P^*_{\mathcal E(Q)}(I))>0$. the inequality can result entirely from the simpler system losing access. to establish new access, identify the newly exploited source. for two attainable designs net power improves only if $\Delta P_{\mathrm{retained}}>\Delta C$, counting the cost of producing the change.

### one energy budget

organisms can leave chemical free energy unexploited, spend work creating structure or generate cues that reveal an independent supply. a resource transferred from one organism to another enters the system-wide account only once. for a common reference temperature $T_0$, the exergy balance is

$$
P_{\mathrm{in}}=P_{\mathrm{out}}+T_0\dot S_{\mathrm{generated}}+\frac{d\mathcal B_{\mathrm{stored}}}{dt}.
$$

outflow, destruction of work potential by entropy production and storage account for the input. internal transfers cancel. drawing down reserves can support temporary expansion. harvesting can also eliminate the very correlations that would make a later prediction useful.

**the ecological conjecture concerns the renewal of opportunities for prediction within a constrained supply of work.** the beneficiary may belong to another lineage. what advances the community’s predictive frontier can impose a cost on the lineage that initiated the change.

*project*  [priced ladder](https://chatgpt.com/library?file_id=libfile_fde3_f-57aa47032aa08191b0ed8cd1e4e40e3d_b74174a332f481918b99b71171c94189&account_id=personal) · [coordination and reinvestment](https://chatgpt.com/library?file_id=libfile_fde3_f-7eb9de64118481918da8b4d0aa8974cf_b74174a332f481918b99b71171c94189&account_id=personal) · [information and work](https://chatgpt.com/library?file_id=libfile_fde3_f-caca4d5d7f8c8191a9affb6efc436c5e_b74174a332f481918b99b71171c94189&account_id=personal)

*literature*  [boyd (2017)](https://doi.org/10.1007/s10955-017-1776-0) · [seoane (2018)](https://doi.org/10.1098/rsos.172221) · [laland (2016)](https://doi.org/10.1007/s10682-016-9821-z)

## what selects for greater complexity?

a change in the net return to prediction can have three different physical origins. the distinction determines what an increase in predictive complexity would allow us to infer about the development of the system.

### access to previously inaccessible work

access is our leading explanation for expansion. the additional distinction allows a system to capture work that the best simpler strategy could not profitably obtain. the strongest evidence would establish both the informational requirement of that return and an increase in the range of resources the system can exploit.

### protection of an existing return

loss avoidance can select for increasingly elaborate prediction while the gross value of the resource remains fixed. in the coordination model, the partners must keep their actions predictable to each other while making interception more difficult. unconstrained randomization would destroy coordination. a better observer can renew the advantage of another refinement.

the distinction can be tested by following the work. does the more capable system capture a previously unexploited resource, or does it retain work that would otherwise have gone to another system? a single innovation could do both. the two contributions require different comparisons.

### efficiency and financing

when the same outcome can be achieved with less dissipation, the saving can fund construction, maintenance or more copies. at a fixed task, efficiency can favour a smaller representation. minimizing nonpredictive memory need not increase total capacity. the original manuscript establishes a route from savings to predictive refinement at fixed memory. establishing a tendency toward larger or more general representations requires an additional argument.

**the same increase in predictive information can therefore accompany expansion of the total harvest, redistribution of an existing harvest or a reduction in the cost of obtaining it.** which relationship drives the historical tendency is an empirical question. a theory of successive increases in the scale of energy use has a particular reason to start with access.

*project*  [july manuscript](https://chatgpt.com/library?file_id=libfile_fde3_f-f0b7c8a674588191897e70e52b8f725e_b74174a332f481918b99b71171c94189&account_id=personal) · [ladder of gradients](https://chatgpt.com/library?file_id=libfile_fde3_f-a222e38379a081918f2984487830b937_b74174a332f481918b99b71171c94189&account_id=personal) · [host and observer model](https://chatgpt.com/library?file_id=libfile_fde3_f-ac68812c1a4481919bdcc9b765a92ecf_b74174a332f481918b99b71171c94189&account_id=personal) · [coordination and reinvestment](https://chatgpt.com/library?file_id=libfile_fde3_f-7eb9de64118481918da8b4d0aa8974cf_b74174a332f481918b99b71171c94189&account_id=personal)

*literature*  [still (2012)](https://doi.org/10.1103/PhysRevLett.109.120604) · [seoane (2023)](https://doi.org/10.1103/PhysRevE.108.044407)

## the direction of evolutionary change

the proposed tendency concerns the greatest predictive capability that can be sustained in a population. new opportunities can support a small number of highly capable systems while most individuals continue to occupy niches that reward simplicity. the frontier can therefore rise while the typical individual remains simple. in the reported time series, the mean rose from one to about 3.7 while the median stayed at one. the lower mean in a separate comparison concerned different supply levels.

### a directional tendency needs a comparison

define the frontier as the greatest value maintained above a specified abundance for a specified interval. report the current frontier, mean and median separately. a maximum over the entire previous history cannot record a decline.

a single unbiased diffusing trait typically spreads over a distance of order $\sqrt t$. a neutral branching population can nevertheless generate an approximately linear advance in its most extreme member. in the ladder, favourable changes can instead yield a frontier proportional to the square root of time if each successive type takes proportionally longer to establish. **the evidence for direction is the change in the persistent frontier attributable to the predictive advantage.** the comparison must account for population size, variation, turnover and elapsed time.

### a ratchet and a source of direction are distinct

when several components become mutually dependent, simplifying any one of them can be costly even if the simpler combination remains viable. this can preserve an acquired capability after the original advantage has diminished. the same dependence can impede its acquisition. evidence for a ratchet requires a difference between forward and reverse accessibility under specified conditions.

the old organization can also remain viable elsewhere in the community. coexistence concerns the persistence of alternative strategies. dependence concerns the routes available to a particular lineage. displacement, coexistence and costly reversal therefore require separate explanations.

### what determines the rate?

the waiting time for an innovation includes the time to generate an appropriate variant, finance it, escape early loss and establish it in competition. if an improvement requires several coordinated changes, a large potential gain can coexist with a long delay. a discontinuity in the best available design and an abrupt advance in an evolving population are therefore separate predictions.

*project*  [ladder of gradients](https://chatgpt.com/library?file_id=libfile_fde3_f-a222e38379a081918f2984487830b937_b74174a332f481918b99b71171c94189&account_id=personal) · [coordination and reinvestment](https://chatgpt.com/library?file_id=libfile_fde3_f-7eb9de64118481918da8b4d0aa8974cf_b74174a332f481918b99b71171c94189&account_id=personal) · [predictive reach](https://chatgpt.com/library?file_id=libfile_fde3_f-0527e044fc9481918ae5b06ec5a1da51_b74174a332f481918b99b71171c94189&account_id=personal)

*literature*  [roberts (2013)](https://doi.org/10.1214/12-AOP753) · [knoll (2000)](https://doi.org/10.1666/0094-8373(2000)26%5B1:DITHOL%5D2.0.CO%3B2) · [vermeij (2019)](https://doi.org/10.1017/pab.2019.34)

## what would have to increase?

**selection rewards consequences of prediction. under what conditions does it also favour representations in which each retained bit predicts a larger part of the environment?**

the capacity of a record $M$ with $d_M$ distinguishable states is $B=\log_2 d_M$ bits. the predictive information $I(M;Y)$ measures the uncertainty it resolves about a specified future. its predictive extent $L$ measures how many distinct future conditions it can forecast to a stated accuracy and deadline. its predictive reach is the extent per bit of retained capacity.

$$
\mathcal R=\frac{L}{B},\qquad
\Delta\mathcal R>0\ \Longleftrightarrow\ 
\frac{\Delta L}{\Delta B}>\frac{L}{B}
\quad(B>0,\ \Delta B>0).
$$

the additional capacity must cover more per bit than the existing representation covers on average. an innovation can increase predictive information, extend the range of successful forecasts and pay for itself while failing this test. the central question for a theory of rising reach is why the innovations favoured by competition should disproportionately satisfy it.

### what permits reuse?

one retained distinction can resolve uncertainty about many outcomes if those outcomes depend on a common regularity. for a finite collection of discrete targets $Y=(Y_1,\ldots,Y_n)$, let $C(Y)$ be the sum of their individual entropies less their joint entropy. then

$$
\sum_j I(M;Y_j)\le B+C(Y).
$$

independent targets allow at most $B$ bits of summed predictive information. shared structure permits the sum to exceed the capacity of the record. for unit-weight targets that each require at least $\delta$ bits to meet the forecast standard, this gives $L\delta\le B+C(Y)$. the same bit cannot be counted again as independent thermodynamic fuel. conversely, many copies of one predictor can increase population size without changing the joint information $I(M_1,\ldots,M_n;Y)$.

### the comparison has to be physical

fix the targets, spatial and temporal resolution, acceptable error and improvement over an observer without the record. report distinct domains separately unless their weights have a physical justification. a learned rule, a clock or an external archive may carry most of the relevant information. count that capacity or state what is supplied in common. density, joint knowledge and individual reach can move independently.

for example, one bit shared across eight sites yields eight sites per bit. buying an independent forecast for a valuable ninth site raises coverage to nine while reducing reach to 4.5. the ninth forecast can still be profitable.

*project*  [predictive reach](https://chatgpt.com/library?file_id=libfile_fde3_f-0527e044fc9481918ae5b06ec5a1da51_b74174a332f481918b99b71171c94189&account_id=personal)

*literature*  [bialek (2001)](https://doi.org/10.1162/089976601753195969) · [tishby (1999)](https://arxiv.org/abs/physics/0004057) · [shalizi (2001)](https://doi.org/10.1023/A:1010388907793)

## why a part can represent a larger whole

a large environment can have relatively few distinctions that matter to a given set of futures. two histories that imply exactly the same distribution of those futures can be represented by the same state without predictive loss. when the number of distinct forecast distributions is finite, that number gives the fewest states an exact deterministic representation needs.

**the regularities of the environment determine what can be compressed. the consequences of error determine what is worth preserving. the cost of representation supplies a reason to discard the rest.**

### when knowledge can grow faster than memory

in the constant-velocity model, position at time $t$ is $(t+1)v$ for a speed $v$ between zero and one. with an error tolerance of half a unit, a $B$-bit record of speed guarantees accuracy through $2^B-1$ future times, up to the supplied horizon. the number of bits required grows only logarithmically in the extent. if uncertainty instead doubles at every step, the same budget covers only $B$ steps. both laws of motion have short descriptions. sensitivity to what remains unknown determines how far the description can be used.

suppose the required time is revealed after encoding. six bits guarantee a correct answer through 63 times when the targets share one speed and only three when their speeds are independent, with each individual task unchanged. announcing the time before encoding eliminates this advantage. **a general representation has particular value when it must be acquired before its future use is known.**

### why knowledge can extend beyond action

a few profitable applications can finance knowledge of a regularity whose other implications have little bearing on survival. the laws used for local navigation also support astronomical predictions about systems we cannot visit. the range of phenomena a system can predict can then extend far beyond the range it can physically influence. each implication need not pay for itself individually.

a further question is whether systems rewarded for very different tasks converge on the same internal distinctions. convergence across tasks would provide evidence that the organization of the representations reflects enduring structure in the environment. self-similarity would require the additional result that specified relations persist across changes of scale.

*project*  [predictive reach](https://chatgpt.com/library?file_id=libfile_fde3_f-0527e044fc9481918ae5b06ec5a1da51_b74174a332f481918b99b71171c94189&account_id=personal)

*literature*  [shalizi (2001)](https://doi.org/10.1023/A:1010388907793) · [marzen (2016)](https://doi.org/10.1007/s10955-016-1520-1) · [kawan (2018)](https://doi.org/10.1016/j.sysconle.2018.01.011) · [koch-janusz (2018)](https://doi.org/10.1038/s41567-018-0081-4)

## what constitutes a stage of development?

a stage can be defined by the opportunities accessible under an existing organization of sensing, prediction and action. expansion can initially proceed by replication. a transition becomes necessary when access to a further return depends on changing the organization itself.

### a local ceiling

a local ceiling occurs when the existing organization has exhausted the profitable changes available to it. a more precise representation, a longer predictive horizon or a different means of acting may extend the accessible range. where a change in physical design alone suffices, the proposed informational explanation has to be narrowed.

### a transition barrier

a successor can sustain itself even when no precursor can afford its construction. suppose a candidate transition has cumulative expenditure $K(t)$ and cumulative receipts available for construction $G(t)$, after essential commitments. the least initial reserve needed to avoid a deficit along this particular route is

$$
E_{\mathrm{bridge}}=\max_{0\le t\le T}\big[K(t)-G(t)\big]_+.
$$

this assumes an ideal store without borrowing or a discharge-rate limit. it measures the deficit before the investment starts paying. the minimum over feasible routes can fall when intermediate capabilities have independent uses, partners share costs or components can be repurposed.

### major evolutionary transitions

szathmáry and maynard smith ask how the storage and transmission of information change. west and colleagues ask when cooperating units become a new individual. the question here is which resource becomes accessible because of the change. these events can occur separately.

genes, nervous systems and shared records differ in update rate, lifetime and the number of users who share the cost. faster revision can track changes that outpace inheritance. a shared discovery can become affordable at a collective scale. identify who finances the change, who inherits the benefit and whether existing units could obtain it independently.

the hypothesis is that an organization can become the constraint on further expansion. whether moving that constraint requires a new predictive medium, a new individual, both or neither should follow from the conditions of access.

*project*  [reinvestment checks](https://chatgpt.com/library?file_id=libfile_fde3_f-9019b03c39148191a67e46eaccaada4e_b74174a332f481918b99b71171c94189&account_id=personal) · [priced ladder](https://chatgpt.com/library?file_id=libfile_fde3_f-57aa47032aa08191b0ed8cd1e4e40e3d_b74174a332f481918b99b71171c94189&account_id=personal) · [predictive reach](https://chatgpt.com/library?file_id=libfile_fde3_f-0527e044fc9481918ae5b06ec5a1da51_b74174a332f481918b99b71171c94189&account_id=personal)

*literature*  [tottori (2025)](https://doi.org/10.1103/nz4j-tyv1) · [knoll (2000)](https://doi.org/10.1666/0094-8373(2000)26%5B1:DITHOL%5D2.0.CO%3B2) · [szathmáry (1995)](https://doi.org/10.1038/374227a0) · [west (2015)](https://doi.org/10.1073/pnas.1421402112)

## energy return and the cost of replacement

a unit of capacity that lasts long enough can help build its replacement. this relationship connects the original hypothesis about predictive organization to the energy return on investment literature. its meaning depends on whose inputs, output and lifetime we count.

### what the two ratios share

let $P$ be steady usable power from fully utilized equipment, $e$ the construction work per watt, $\tau$ the mean service life and $f$ the fraction of output available for replacement and expansion. with constant productivity, proportional retirement and no subsidy or reserve drawdown,

$$
\frac{dP}{dt}\le\frac{fP}{e}-\frac{P}{\tau}.
$$

using the same energy quality and boundary for inputs and outputs, with operating costs already deducted, $e$ is also the payback time. the lifetime return on construction work is $\mathrm{EROI}=P\tau/(eP)=\tau/e$. positive growth therefore requires

$$
f\,\mathrm{EROI}>1.
$$

this is the construction boundary used in the simple lifetime calculation of gutowski and colleagues. including operating inputs in the denominator changes the ratio. a growing fleet’s annual output divided by annual investment can also differ sharply from one unit’s lifetime return.

in the july model, $\eta\alpha/(\ell\lambda)$ has the same form. a unit of predictive organization lasts $1/\lambda$ on average and earns $\alpha$ per unit time at construction cost $\ell$. in either case, equality at one permits replacement at best. a high lifetime return can coexist with a shortage of work when construction is due.

**two collectors can have equal lifetime returns and replace themselves at different speeds.** at fixed return and reinvestment fraction, the upper bound on proportional growth is inversely proportional to service life. the rate at which the investment is recovered matters when the opportunity is temporary.

### when is further expansion informational?

better prediction could open a source, prolong service life or reduce construction losses. simpler equipment might do the same. compare those alternatives while accounting for materials, sites, heat rejection and transport time.

a kardashev category describes a scale of energy use. the question is which paths to that scale can pay for each intervening change, and where a change in predictive capability becomes indispensable.

*project*  [july manuscript](https://chatgpt.com/library?file_id=libfile_fde3_f-f0b7c8a674588191897e70e52b8f725e_b74174a332f481918b99b71171c94189&account_id=personal) · [predictive reach](https://chatgpt.com/library?file_id=libfile_fde3_f-0527e044fc9481918ae5b06ec5a1da51_b74174a332f481918b99b71171c94189&account_id=personal)

*literature*  [murphy (2011)](https://doi.org/10.3390/su3101888) · [gutowski (2010)](https://doi.org/10.1109/ISSST.2010.5507729) · [carbajales-dale (2019)](https://doi.org/10.1007/s41247-019-0065-8) · [kardashev (1964)](https://adsabs.harvard.edu/pdf/1964SvA.....8..217K.pdf) · [wright (2023)](https://doi.org/10.3847/1538-4357/acf44f)

## which ceilings are fundamental?

a current technology, an evolutionary path and a physical law constrain different sets of possibilities. an absolute ceiling requires an argument over all admissible implementations under the stated boundary conditions. failure of a particular design establishes a limit only for that design.

### predictability and causal access

if a record $M$ is made entirely from an observed history $H$, then its information about a fixed future $Y$ obeys

$$
I(M;Y)\le\min\{B,I(H;Y)\}.
$$

memory cannot recover information absent from the history. in the original exogenous first-order markov model the very next state screens off the record from later states. extending the future block therefore leaves the measure unchanged. partial observations, latent structure or a different target can change this conclusion. a bound on available prediction does not generally bound the memory needed to attain it.

a steady source can be harvested without forecasting fluctuations. independent future disturbances can defeat even an exact model of present conditions. between these cases the return depends on which distinctions persist until an action can take effect. observation and communication delays can make an otherwise predictable return inaccessible.

### power, time and the ultimate limit

a finite supply caps a capability if its least continuing power cost across feasible designs eventually exceeds that supply. in the ladder, if a type of depth $k$ needs $ku$ power per member, has at least $x_{\min}$ members in consistent density units and shares total power $P$, then $kx_{\min}u\le P$. turning this into a bound on reach would require a lower bound on the cost of reliable coverage at a stated speed, lifetime and accuracy.

landauer’s erasure bound supplies no universal maintenance power per stored bit. a system may save power by slowing its operations, yet lose the ability to act by a deadline. a history can cross many local ceilings without admitting indefinite expansion. as gradients decline, the ability to update, communicate or use a record may disappear well before the record itself.

the open physical question is how little work a representation can require at a given temperature, subject to a specified error rate, lifetime and time to act. a bound that neglects any of these may admit solutions that cannot serve the intended purpose.

*project*  [july manuscript](https://chatgpt.com/library?file_id=libfile_fde3_f-f0b7c8a674588191897e70e52b8f725e_b74174a332f481918b99b71171c94189&account_id=personal) · [ladder of gradients](https://chatgpt.com/library?file_id=libfile_fde3_f-a222e38379a081918f2984487830b937_b74174a332f481918b99b71171c94189&account_id=personal) · [predictive reach](https://chatgpt.com/library?file_id=libfile_fde3_f-0527e044fc9481918ae5b06ec5a1da51_b74174a332f481918b99b71171c94189&account_id=personal)

*literature*  [landauer (1961)](https://doi.org/10.1147/rd.53.0183) · [wolpert (2019)](https://doi.org/10.1088/1751-8121/ab0850) · [lloyd (2000)](https://doi.org/10.1038/35023282)

## density, recovery and representation

the answer to whether maximum information density can coexist with recoverability depends on which maximum is being considered. a finite register with $d$ distinguishable states can represent $d$ equally likely messages perfectly. its average state has maximum entropy. if the same uniform distribution is used independently of the message, its entropy is unchanged and recoverability falls to zero. both extremes are possible at the same capacity.

### stability and lifetime

for independent thermally activated escape at rate $\nu\exp[-E_b/(k_{\mathrm B}T)]$, requiring failure probability at most $\varepsilon$ over time $t$ gives

$$
E_b\ge k_{\mathrm B}T\ln\!\left(\frac{\nu t}{-\ln(1-\varepsilon)}\right).
$$

the barrier can amount to tens of thermal units. this stability requirement sets no universal price per operation or number of bits per atom. a four-letter dna sequence allows at most two raw bits per nucleotide. the hot radiation computer considered by lloyd illustrates a different energy, volume and lifetime regime. useful density, retention, update speed and cooling must be specified jointly.

### the gravitational comparison

a stationary schwarzschild horizon of area $A$ has entropy $A/(4\ell_{\mathrm P}^2\ln 2)$ in bits, with $\ell_{\mathrm P}$ the planck length. collapse can reach this entropy scale without any history of improving forecasts. the area law supplies no universal ordering by bits per volume. a classical horizon blocks outgoing signals. recovery from radiation in quantum models depends on the state, access to the radiation and decoding resources.

a holographic code can preserve a logical state in a boundary representation. a predictor can discard all distinctions irrelevant to a future. neither construction establishes a readable device at the gravitational bound. for fixed size, energy, temperature and lifetime, how close can a device come to the relevant entropy bound while preserving a message for a specified reader by a deadline? how much can it also predict?

ordinary matter provides a useful comparison at controlled energy and size. an ideal photon gas has entropy proportional to $V^{1/4}E^{3/4}$ for volume $V$ and energy $E$. this is a benchmark for a particular system. comparing it with a black hole at equal radius alone changes the energy as well.

*project*  [predictive reach](https://chatgpt.com/library?file_id=libfile_fde3_f-0527e044fc9481918ae5b06ec5a1da51_b74174a332f481918b99b71171c94189&account_id=personal)

*literature*  [bekenstein (1973)](https://doi.org/10.1103/PhysRevD.7.2333) · [bousso (2002)](https://doi.org/10.1103/RevModPhys.74.825) · [hayden (2007)](https://doi.org/10.1088/1126-6708/2007/09/120) · [almheiri (2021)](https://doi.org/10.1103/RevModPhys.93.035002) · [preskill (2025)](https://www.preskill.caltech.edu/ph219/chap10_6A_2022.pdf)

## a boundary, a model and a prediction

how much information reaches a system across its boundary? what does it retain? what does that record enable it to predict? each question concerns a different relationship between a part of the world and its surroundings.

### a markov blanket

let $C$ be an interior, $D$ a boundary layer and $E$ the exterior. in a finite-range classical equilibrium lattice without extra global constraints, a sufficiently thick layer can separate the two sides statistically, $C\perp E\mid D$. this is the markov blanket condition. for $d$ states per boundary site,

$$
I(C,D;E)=I(D;E)\le |D|\log_2 d.
$$

the relation holds at one instant. repeated interactions can transmit far more over time. it gives no lower bound on how much the interior retains about a future. even an interior independent of everything outside it satisfies the condition.

### friston’s free energy principle

friston asks when a persistent system can be described as inferring its surroundings. in stationary formulations, additional conditions can allow expected internal states to encode estimates of external states. for example, two blanket states with the same expected internal state must give the same external estimate for that estimate to be a function of the internal mean. conditional independence alone does not ensure this. the roles of sensory and active states also require dynamical assumptions.

auletta applies this perspective to chemotaxis and metabolism. variational free energy is a statistical objective, conventionally measured in nats. the usable work in our account is measured in joules. connecting the two requires a physical process with a specified source and work output. **even if inference accompanies persistence, why would its predictive scope increase?**

### which distinctions survive compression?

a photograph of a mountain might predict sunset from its skyline while telling us little about landslides. a table of sunset times may serve as well. a holographic code instead specifies which observables can be reconstructed. sufficiency for a question is the connection. self-similarity across scales requires a further result.

compressibility permits extensive knowledge. physical costs and benefits can favour it. evolution can preserve it. whether some deeper principle favours self-modelling remains open.

*project*  [predictive reach](https://chatgpt.com/library?file_id=libfile_fde3_f-0527e044fc9481918ae5b06ec5a1da51_b74174a332f481918b99b71171c94189&account_id=personal)

*literature*  [wolf (2008)](https://doi.org/10.1103/PhysRevLett.100.070502) · [friston (2013)](https://doi.org/10.1098/rsif.2013.0475) · [da costa (2021)](https://doi.org/10.1098/rspa.2021.0518) · [biehl (2021)](https://doi.org/10.3390/e23030293) · [auletta (2013)](https://doi.org/10.3390/e15010311) · [pastawski (2015)](https://doi.org/10.1007/JHEP06(2015)149)

## the prevalence and limits of intelligence

**the conditions under which an environment can sustain intelligence may differ substantially from the conditions under which intelligence is likely to develop in it.**

an environment can support abundant life by rewarding a single repeatable process. another with the same power can strongly reward general prediction while supporting few viable precursors. the comparative variables include variability, persistence of correlations, diversity of opportunities, the extent of ecological feedback and the duration of favourable conditions.

### what earth can establish

earth supplies one realized path. cyanobacterial clocks can confer an advantage when their rhythm matches the environment. anticipatory regulation can also evolve under a new sequence of events, as on page 24. oxygenation illustrates how earlier life can change the energetic opportunities of its successors. chemistry alone could open that access, so the informational requirement remains to be shown.

for a route in which intelligence $G$ requires cumulative prediction $C$ and life $L$, the probability by a common deadline obeys

$$
\Pr(G)=\Pr(L)\Pr(C\mid L)\Pr(G\mid C,L).
$$

the factors need separate estimates. this assumes nested events, without assuming independent waiting times. a possible criterion for the last transition is transfer of a representation to genuinely new tasks. high reach within one family of tasks alone cannot establish general intelligence.

### what physical bounds can predict

for an advanced system, total stored information can continue to rise while communication delays fragment it into regions that can no longer coordinate. heat rejection and transport may constrain the scale of action long before a comparable limit on prediction. the extent of what can be known, what can be acted upon and what can be sustained collectively can diverge.

which of these constraints can living systems alter, and which remain even with the best forecasts the environment permits?

physical bounds can exclude histories and identify environments in which a proposed path is possible. estimating frequencies additionally requires a distribution of environments, rates of innovation and establishment, and an account of the selection implicit in observing a world on which observers arose.

*project*  [predictive reach](https://chatgpt.com/library?file_id=libfile_fde3_f-0527e044fc9481918ae5b06ec5a1da51_b74174a332f481918b99b71171c94189&account_id=personal)

*literature*  [woelfle (2004)](https://doi.org/10.1016/j.cub.2004.08.023) · [mahilkar (2022)](https://doi.org/10.3389/fmicb.2021.796228) · [mills (2025)](https://doi.org/10.1126/sciadv.ads5698) · [kipping (2020)](https://doi.org/10.1073/pnas.1921655117) · [wright (2023)](https://doi.org/10.3847/1538-4357/acf44f) · [balbi (2025)](https://doi.org/10.1089/ast.2024.0082)

---

*research programme*

## what the existing work leaves open

our question is when the work required to acquire information and the information required to obtain work repeatedly favour each other. related questions concern changing the selective environment (page 12), major transitions (17), energy return (18) and the free energy principle (21). pages 25–26 draw out the implications for our hypothesis.

### history and mechanism

knoll and bambach organized life’s history into six major trajectories. vermeij emphasized the historical growth of power through competition. these motivate a test at each proposed transition. did a new representation change the accessible supply, or could the same gains have followed from a different chemistry, greater abundance or a larger physical apparatus?

boyd, mandal and crutchfield connect environmental correlations to the memory an engine needs. still and colleagues identify a cost of retaining information that soon becomes irrelevant. piñero and colleagues bound replicator production using information. the central issue here is what happens to that return and how it changes subsequent opportunities.

### the closest comparisons

seoane and solé study the exhaustion of rewards for prediction and the escalation of complexity under parasitism. these are direct comparisons for the ladder and the arms race. tottori and kobayashi show that an optimal controller can change abruptly as resource constraints change. the evolutionary problem also requires a path to that controller.

chen’s cellular-automaton study offers a useful counterexample. charging for internal variability can favour economical controllers. this challenges a general claim that energetic costs drive greater complexity. to test the conditional thesis, vary whether additional work genuinely requires prediction while holding the cost rule fixed.

### different definitions of information

the functional information in the programme of wong, hazen and colleagues concerns the rarity of configurations achieving a specified performance. the predictive information of bialek and colleagues concerns dependence between past and future. reach concerns the range of forecasts obtained from a representation. a trend in any one requires a separate argument to imply a trend in another.

*project*  [short charter](https://chatgpt.com/library?file_id=libfile_fde3_f-10def802d0ec8191b816aacbbd483c09_b74174a332f481918b99b71171c94189&account_id=personal) · [information and work](https://chatgpt.com/library?file_id=libfile_fde3_f-caca4d5d7f8c8191a9affb6efc436c5e_b74174a332f481918b99b71171c94189&account_id=personal) · [predictive reach](https://chatgpt.com/library?file_id=libfile_fde3_f-0527e044fc9481918ae5b06ec5a1da51_b74174a332f481918b99b71171c94189&account_id=personal)

*literature*  [pinero (2026)](https://doi.org/10.1038/s42005-026-02527-5) · [wong (2023)](https://doi.org/10.1073/pnas.2310223120) · [seoane (2018)](https://doi.org/10.1098/rsos.172221) · [tottori (2025)](https://doi.org/10.1103/nz4j-tyv1) · [chen (2026)](https://doi.org/10.1140/epjs/s11734-026-02382-z)

## what has been measured in living systems?

**how much of an observed advantage can we trace from the acquisition of information to the acquisition of work?**

### an information–performance curve

mattingly and colleagues estimated the rate at which the signalling pathway of e. coli acquires information and measured the cells’ mean uphill drift. across shallow gradients of steepness $g$ in inverse millimetres, their central fits give $\dot I\simeq 0.22g^2$ bits per second and $v_d\simeq4.30g$ micrometres per second. eliminating $g$ gives a square-root relationship over the measured range.

*values calculated from the central fits in figure 3a–c of mattingly et al. (2021)*

| steepness (1/mm) | signal-to-kinase information (bits/s) | uphill drift (μm/s) |
| ---: | ---: | ---: |
| 0.10 | 0.0022 | 0.43 |
| 0.20 | 0.0088 | 0.86 |
| 0.40 | 0.0352 | 1.72 |

the cells reached about 65 per cent of the model’s speed bound for the encoded information. later work found substantial losses between molecular arrivals and internal signalling. efficient use of a signal can coexist with limited sensing.

### how close is this to the curve on page 2?

the gradient varied. the rate of incoming information leaves open how much the cell knows about its future when it acts. the same drift speed might deliver access to rich fuel or to an unrewarding cue. ni and colleagues related investment in motility to its competitive benefit, bringing the comparison closer to selection.

page 2 asks for the greatest gross power available at a given predictive capacity within one environment. a measured return in watts for one strategy would give a lower bound on that optimum. the broader question is how the achievable return changes when the system acts on what it knows.

### the evolution of anticipation

in laboratory evolution studies, lópez garcía de lomana and colleagues found new anticipatory responses in yeast. mahilkar and colleagues found evolved regulation in e. coli that improved fitness under a later challenge. mitchell and colleagues also observed loss of anticipation after an association changed. **the cue sequence was supplied. could using one prediction change which further predictions pay?**

*project*  [information and work](https://chatgpt.com/library?file_id=libfile_fde3_f-caca4d5d7f8c8191a9affb6efc436c5e_b74174a332f481918b99b71171c94189&account_id=personal) · [predictive reach](https://chatgpt.com/library?file_id=libfile_fde3_f-0527e044fc9481918ae5b06ec5a1da51_b74174a332f481918b99b71171c94189&account_id=personal)

*literature*  [mattingly (2021)](https://doi.org/10.1038/s41567-021-01380-3) · [mattingly (2026)](https://doi.org/10.1038/s41567-025-03111-4) · [ni (2020)](https://doi.org/10.1073/pnas.1910849117) · [mitchell (2009)](https://doi.org/10.1038/nature08112) · [de lomana (2017)](https://doi.org/10.1093/gbe/evx116) · [mahilkar (2022)](https://doi.org/10.3389/fmicb.2021.796228)

## an order of inquiry

**the first question is whether a return requires prediction. the central question is why that requirement would arise repeatedly.** the questions in between concern what connects one advance to another.

### 1  establish when prediction is necessary

what part of a given supply is inaccessible without distinguishing more about the future? the best simpler alternative sets the standard. where it can obtain the same return, the explanation may concern efficiency or protection. the case for access begins where the simpler alternative falls short.

### 2  distinguish the two consequences of success

once a return has been identified, two questions can proceed independently. does enough of it remain available to make a further capability affordable? does exploitation change the environment in a way that makes such a capability more valuable? the first concerns the means of acquiring knowledge. the second concerns the demand for it.

### 3  explain the transition from one opportunity to another

the first demonstration worth seeking is a second profitable capability whose development became more likely because the first was used. if only the means changed, the result would explain progress through pre-existing opportunities. if only their value changed, we would have an ecological explanation with the financing still to be accounted for.

the next question is which independently identifiable properties of an environment make this dependence recur. if the sequence has to be supplied in advance, our result remains a theory of how systems move through a given sequence. its origin remains unexplained.

### 4  establish what accumulates

the question of reach begins with the first return. a historical tendency requires the recurrence in step 3. if profitable advances repeatedly increase total predictive information while the extent predicted per bit stays fixed, the explanation of accumulation survives. the conjecture about increasingly general knowledge would have to be narrowed.

### 5  relate possible histories to likely ones

the conditions for entry and the physical limits can be studied from the outset. claims about prevalence must wait for an account of the paths between them. what an environment could support, what can develop from a given beginning and what is likely to arise in the available time are three different questions.

*related sections*  [necessity](#when-information-is-necessary) · [recurrence](#deriving-recurrence) · [measurement](#what-would-have-to-increase) · [predictions](#what-would-distinguish-the-hypothesis)

## what would distinguish the hypothesis?

**two environments could offer the same initial return to every level of prediction and still favour very different histories of predictive development.** the difference would lie in how the use of one capability changes the prospects of acquiring another.

### persistence and the growth of prediction

the free energy principle asks under what conditions a persistent system can be understood as modelling its surroundings. even where this interpretation holds, its model might remain adequate indefinitely. our hypothesis predicts a tendency toward greater predictive capability where inadequacies of the existing model repeatedly exclude its bearer from otherwise available work.

a highly predictable, abundant supply can therefore sustain very little development of prediction. a smaller supply can sustain more if progressively finer distinctions govern access to enough of it. a wholly unpredictable supply offers little advantage to a forecast either.

### why equal returns could lead to unequal development

energy return on investment concerns what a capability can finance. niche construction concerns how activity changes selection. the stronger hypothesis connects them. **a gain should have a larger effect on the development of a successor where earning that gain also makes the successor’s prediction more valuable.**

the outcome depends on who receives the work and who encounters the changed opportunity. either can occur without the other. a major transition that brings the benefits and costs within the same reproducing unit could bring them together. a change in individuality alone gives no reason to expect the predictive frontier to rise.

### the additional prediction about reach

when many future demands depend on a common regularity, a representation acquired before its use is known can serve several purposes. its advantage over specialization should diminish when the use is known in advance. this difference should be weaker where the demands depend on independent facts.

theories of compression can explain the economy of such a representation. the further conjecture is that its returns help finance representations of still greater scope. the maximum reach could then rise even as most individuals continue to specialize.

the individual effects have precedents. **what we are proposing is a relationship between them that recurs often enough to give a history a direction.** whether any broad class of physical environments has that property remains the central open question.

*project*  [short charter](https://chatgpt.com/library?file_id=libfile_fde3_f-10def802d0ec8191b816aacbbd483c09_b74174a332f481918b99b71171c94189&account_id=personal) · [information and work](https://chatgpt.com/library?file_id=libfile_fde3_f-caca4d5d7f8c8191a9affb6efc436c5e_b74174a332f481918b99b71171c94189&account_id=personal) · [predictive reach](https://chatgpt.com/library?file_id=libfile_fde3_f-0527e044fc9481918ae5b06ec5a1da51_b74174a332f481918b99b71171c94189&account_id=personal)

*literature*  [friston (2013)](https://doi.org/10.1098/rsif.2013.0475) · [gutowski (2010)](https://doi.org/10.1109/ISSST.2010.5507729) · [laland (2016)](https://doi.org/10.1007/s10682-016-9821-z) · [west (2015)](https://doi.org/10.1073/pnas.1421402112) · [tishby (1999)](https://arxiv.org/abs/physics/0004057) · [moffett (2022)](https://doi.org/10.1103/PhysRevE.105.014403)

---

*supporting studies*

## can prediction finance its own improvement?

in the july construction two kinds of memory slot retain the same amount about the present. one records a persistent feature, the other a feature that quickly becomes irrelevant. in still’s driven protocol, if $m$ and $q$ measure present and predictive information in bits, the mean dissipation in the specified work step is $k_{\mathrm B}T\ln 2\,(m-q)$. this term is a lower bound on dissipation over the full protocol.

### the origin of the dividend

at fixed $m$, replacing irrelevant information with predictive information reduces this loss. a mechanism is needed to recover and route the saving before it becomes available for construction. the choice $J=0$ removes independent harvesting in this realization. a separate harvest could be included if it represents different work. the same saving cannot be credited twice.

**the incentive to reinvest depends on how future earnings respond to present investment.** for the seeded linear-return model, $R=\alpha/(\ell\lambda)>1$ gives a long-run growth optimum $\eta^*=1/\sqrt R$. at $R=4$ the finite calculation gives about 0.504. when a prediction-independent input is matched to the same mean return at half reinvestment and then held fixed, the optimum moves to zero. equal income at a single operating point can conceal opposite incentives to invest.

### the first unit and the marginal unit

in the finite model starting empty at half reinvestment, a reverse transfer from the output reservoir funds the first build with calculated probability 0.99968. the subsequent stationary net output is positive. the source of the initial investment and the source of ongoing replacement are different.

at 30 per cent reinvestment, above the model’s 25 per cent threshold, the seeded deterministic solution sustains about 33 predictive slots. the finite network averages 3.66 and spends about 85 per cent of stationary time empty. amplification of an existing seed, establishment after introduction and the fraction of time a system remains active are three distinct properties of the feedback.

### what a physical implementation still owes

after rewiring, the record initially describes the old signal. price its preparation or withhold the established saving on the first cycle. the model routes mean power. a finite reserve must also meet each payment when due. record deficits, overflow and reverse transfers, and specify how buffer throughput scales with the number of slots before taking the large-system limit.

*project*  [july manuscript](https://chatgpt.com/library?file_id=libfile_fde3_f-f0b7c8a674588191897e70e52b8f725e_b74174a332f481918b99b71171c94189&account_id=personal) · [reinvestment checks](https://chatgpt.com/library?file_id=libfile_fde3_f-9019b03c39148191a67e46eaccaada4e_b74174a332f481918b99b71171c94189&account_id=personal)

*literature*  [still (2012)](https://doi.org/10.1103/PhysRevLett.109.120604) · [still (2020)](https://doi.org/10.1103/PhysRevLett.124.050601) · [ehrich (2023)](https://doi.org/10.3389/fphy.2023.1108357)

## from thermodynamic permission to selection

irreversibility gives a direction to spontaneous relaxation. kinetic barriers determine which routes are available and how quickly they are taken. a sustained gradient can maintain organized flows, including convection, without paying for anticipation of a fluctuating environment. no general maximization of entropy production, power or predictive information follows.

### what makes a physical trace useful?

a variable coupled to a persistent external process can carry information about its future. prediction becomes consequential when two histories leave the same immediate opportunity for reaction but require different commitments before the outcome is observable. delays in sensing, travel or preparation can impose this condition. the physical test is whether an alternative response can remove it.

in the two-temperature spring model with ideal sensing and control, a mode with decay rate $\lambda_j$ retains a fraction $\exp(-\lambda_j\tau)$ of its correlation after a delay $\tau$. the positive-work test for that mode is

$$
2\lambda_j\tau<\ln(T_h/T_c).
$$

the cold and hot bath temperatures enter through writing costs and the value of the surviving correlation. equivalently, the squared persistence must exceed $T_c/T_h$. a fractional bit can be useful. longer delays select slower, more spatially extensive modes in the chain. the preferred scale of a representation can therefore depend on the time between observation and effective action.

### what can make the capacity accumulate?

in this model changing the sensor or the actuator alone from zero loses work. a coupled change can pay even though neither component is independently favoured. a rule that improves both according to net work can favour the slowest motion, yet exact zero remains fixed. in the local example, replacing slow control by four equilibrated steps eliminated all profitable placements. eight steps restored twelve. the work per cycle still needs a realizable cycle time to become power.

self-copying provides a separate mechanism of amplification. with heritable differences, differential reproduction changes which arrangements are common. thermodynamics constrains their costs. the sign of selection depends on which returns actually become descendants. the problem of entry is to explain how persistence, transmission of variation and a paying use of prediction first coincide.

*project*  [predictive reach](https://chatgpt.com/library?file_id=libfile_fde3_f-0527e044fc9481918ae5b06ec5a1da51_b74174a332f481918b99b71171c94189&account_id=personal) · [july manuscript](https://chatgpt.com/library?file_id=libfile_fde3_f-f0b7c8a674588191897e70e52b8f725e_b74174a332f481918b99b71171c94189&account_id=personal)

*literature*  [england (2013)](https://doi.org/10.1063/1.4818538) · [barato (2013)](https://doi.org/10.1103/PhysRevE.87.042104) · [chechik (2005)](https://www.jmlr.org/papers/v6/chechik05a.html) · [price (1970)](https://doi.org/10.1038/227520a0)

## how competition changes the return

the proposed direction of selection arises from a difference between the returns to exploiting an occupied source more intensively and the returns to acquiring access to an unoccupied one. depletion can reduce the first while leaving the second intact. whether the difference favours a more capable system depends on how power is converted into descendants.

### what the ladder establishes

in the nested ladder, capacity is heritable and usable power after upkeep finances copying. type $k$ uses the first $k$ replenishing sources, sharing each equally with all eligible consumers at the same uptake rate. each unit of capacity costs $c$ in upkeep power and $e$ in construction work per copy. at turnover rate $d$, its replacement requirement is $u=c+ed$. at equilibrium a resident earns exactly enough to cover upkeep and replacement. a rare successor shares those returns and adds one untouched source of power $S_{k+1}$ per consumer.

its initial growth rate at resident equilibrium is

$$
g_{k+1}=\frac{S_{k+1}-u}{e(k+1)}.
$$

the predecessor’s entire power balance cancels. the condition for invasion is the condition that the additional access finance the additional capability. as the new type becomes common, it draws down the return that made its expansion possible. the surplus available to finance further change can therefore be transient.

### why simpler types may persist

break-even applies to the combination of resources used by each resident. a simpler type can continue to occupy a source because it has lower costs. a sufficiently rich later source can instead support enough costly generalists to displace it. in this model every type coexists precisely when the untouched returns strictly decrease with depth and the final return exceeds $u$, given all types initially present.

the model also identifies a necessary control. if all types have the same copying cost, shared returns cancel from the difference in growth rates even before equilibrium. depletion then ceases to change their relative advantage under this rule.

**the unresolved step is to derive the ordering of access from the physics of prediction.** the same population equations describe any trait that opens a nested sequence of resources. the information requirement of each return must be established independently.

*project*  [ladder of gradients](https://chatgpt.com/library?file_id=libfile_fde3_f-a222e38379a081918f2984487830b937_b74174a332f481918b99b71171c94189&account_id=personal) · [priced ladder](https://chatgpt.com/library?file_id=libfile_fde3_f-57aa47032aa08191b0ed8cd1e4e40e3d_b74174a332f481918b99b71171c94189&account_id=personal)

*literature*  [macarthur (1970)](https://doi.org/10.1016/0040-5809(70)90039-0) · [tilman (1982)](https://press.princeton.edu/books/paperback/9780691083025/resource-competition-and-community-structure) · [steele (2002)](https://doi.org/10.1016/S0377-0427(01)00472-1)

## displacement, coexistence and source size

in the nested ladder, realized power divided by the power required for upkeep and replacement equals one for each persistent type at equilibrium. gross returns remain positive. continued occupation of a simple niche can support reproduction even after its net growth rate has fallen to zero.

### which aspect of depletion matters?

if $\bar p_k$ is the current average return on the first $k$ sources, the difference in growth rates while the next source is untouched is

$$
g_{k+1}-g_k=\frac{S_{k+1}-\bar p_k}{e(k+1)}.
$$

an initially disfavoured variant can become favoured when consumption lowers the shared average through the next source’s return. holding that source fixed and varying the shared returns tests this mechanism more directly than measuring frontier speed.

### when is displacement one-way?

take two sources, both above break-even. the second type can invade the first. if $S_2>S_1$, the established second type leaves the first with a return below its cost. it cannot reinvade. if $S_1>S_2$, both coexist. equality gives a zero initial growth margin for the simpler type against the deeper resident. one-way displacement here is conditional on the maintained resource regime.

in the full model, pool adjacent blocks whenever the later block has at least the earlier block’s mean supply. repeat until the means decrease strictly. only the last type of each block above break-even persists. the same six supplies, reordered, supported six types, four types or one. for $K$ independent, identically distributed continuous supplies all above break-even, the expected number of survivors is the harmonic sum $\sum_{j=1}^K 1/j$.

**the frontier and the diversity of surviving levels can grow at different rates.** the order of source sizes determines which earlier levels are displaced. irregularity by itself does not specify the outcome. what sets source sizes and their order in a natural environment remains open.

in the independent-source case a greater spread in supply at fixed ranking can leave the survivors unchanged. the exact trade-off is between retaining distinct levels and pooling them when a richer later source sustains their displacement. the much stronger idea that greater irregularity always produces a stronger evolutionary ratchet remains unestablished.

*project*  [ladder of gradients](https://chatgpt.com/library?file_id=libfile_fde3_f-a222e38379a081918f2984487830b937_b74174a332f481918b99b71171c94189&account_id=personal)

*literature*  [macarthur (1970)](https://doi.org/10.1016/0040-5809(70)90039-0) · [tilman (1982)](https://press.princeton.edu/books/paperback/9780691083025/resource-competition-and-community-structure) · [steele (2002)](https://doi.org/10.1016/S0377-0427(01)00472-1)

## what an additional observation buys

a memory size measures the capacity to retain distinctions. which distinctions matter depends on the task, the dynamics of the source and the available encoder. a physical basis for the ladder therefore requires a derivation of the best return for a restricted predictor.

### two ways an information requirement can arise

a delayed exact choice among $2^n$ equally likely alternatives permits success probability at most $\min(1,2^{b-n})$ with $b$ retained bits and no other channel. if a correct choice earns as much as an error costs, no smaller record can earn a positive expected return for $b<n$. this constructs a sharp requirement under a specified decision rule. a physical engine must still pay for observation, delay, actuation and reset.

for an unbiased binary stream the reversible correlation-work bound for a window of $k$ symbols, in thermal units per bit, is $W_k=1-H(Y_t\mid Y_{t-k:t-1})$. the marginal contribution is

$$
W_k-W_{k-1}=I(Y_t;Y_{t-k}\mid Y_{t-k+1:t-1}).
$$

a new observation is valuable to the extent that it resolves uncertainty left by the observations already available. in the priced ladder with one shared resource and costs proportional to depth, a deeper variant can invade a break-even resident of depth $m$ precisely when $W_{m+1}-W_m>W_m/m$.

### which budget is being constrained?

in the lag-four example the last three symbols are uninformative. the fourth yields 0.531 bits. a mixture using four slots one quarter of the time yields 0.133 bits at mean depth one. a fixed one-slot window yields zero. an encoder with direct access to the fourth observation can retain just that bit and obtain the full gain. a streaming device must pay for that access.

the stretched string is exactly the least concave majorant for mixtures of the specified windows. the same geometry appears in the ladder’s pooled supplies and in rate–distortion theory. the feasible choices and the resource being averaged differ in all three.

in the supplied mixed signal, a depth-six variant could invade the depth-three resident when the increments were separately available. depths four and five could not. when all consumers competed for one signal even depth six failed. the sharing rule determines whether an informational opportunity is also an ecological opportunity.

*project*  [ladder of gradients](https://chatgpt.com/library?file_id=libfile_fde3_f-a222e38379a081918f2984487830b937_b74174a332f481918b99b71171c94189&account_id=personal) · [priced ladder](https://chatgpt.com/library?file_id=libfile_fde3_f-57aa47032aa08191b0ed8cd1e4e40e3d_b74174a332f481918b99b71171c94189&account_id=personal) · [information and work](https://chatgpt.com/library?file_id=libfile_fde3_f-caca4d5d7f8c8191a9affb6efc436c5e_b74174a332f481918b99b71171c94189&account_id=personal)

*literature*  [boyd (2017)](https://doi.org/10.1007/s10955-017-1776-0) · [marzen (2016)](https://doi.org/10.1007/s10955-016-1520-1) · [shannon (1959)](https://cir.nii.ac.jp/crid/1570572700678969856?lang=en)

## how exploitation changes predictability

one possible ecological mechanism is a redistribution of predictive value over the history of the environment. a system can become more dependent on a longer record even while the total amount of predictable structure declines.

### a test of the mechanism

in the delayed-output model, consumers return an older observation to a shared signal. a deeper resident can thereby make a longer delay relevant to its successor. at the same external supply, the second and third depths invaded in sequence. the fourth failed. controls matching the full next-symbol work bound while placing the information within the resident’s window rejected all three challengers.

across the three resident communities, the deepest predictor’s information about the next symbol rose from 0.041 to 0.313 bits. the full-history information about that symbol fell from 0.466 to 0.325 bits. total mutual information between past and future fell from 0.892 to 0.673 bits.

**an increase in information acquired by the most capable system need not imply an increase in the information available in its environment.** the return to a particular refinement can increase because the useful distinction has moved beyond the reach of the incumbent.

### who pays to create the next opportunity?

the calculation supplied the delay rule and introduced variants by hand. routing the old observation had no explicit energetic price. if another consumer can withhold the signal, retain the same return and avoid its cost, the proposed source of future opportunities may disappear. an unavoidable by-product, a benefit retained by the producer or a stable association between producer and beneficiary could change that result.

there is a second constraint. decomposing a signal into conditional information increments does not establish that they are separately consumable. a controller can erase a correlation by harvesting it. the theory needs to specify what reaches the next consumer, whether the output can be copied or reread, and how its renewal is paid for.

the open problem is to join the two feedbacks in one work account. trace a gain into an inherited or constructed capability, trace its physical effect on the next resource, and measure the new advantage after the costs of producing that effect have been paid.

*project*  [priced ladder](https://chatgpt.com/library?file_id=libfile_fde3_f-57aa47032aa08191b0ed8cd1e4e40e3d_b74174a332f481918b99b71171c94189&account_id=personal) · [information and work](https://chatgpt.com/library?file_id=libfile_fde3_f-caca4d5d7f8c8191a9affb6efc436c5e_b74174a332f481918b99b71171c94189&account_id=personal)

*literature*  [boyd (2017)](https://doi.org/10.1007/s10955-017-1776-0) · [boyd (2017)](https://doi.org/10.1103/PhysRevE.95.012152) · [crutchfield (2003)](https://doi.org/10.1063/1.1530990)

## the limits of escalation

a source of complexity can arise entirely within the population. one partner’s future action becomes an environmental variable for another. a third system can profit by anticipating the same action. the interaction creates a reason both to preserve predictability and to restrict who can exploit it.

### the value of cooperation

a candidate measure is $L_{\mathrm{pair}}/L_{\mathrm{alone}}$, comparing the extent predicted jointly to that of the best independent system at matched resources and a common deadline. this ratio needs a positive baseline. information exchange, correlated errors and duplication must be counted. how an increase in joint prediction translates into extra return is a separate physical relation.

the coordination model supplies a payoff ratio. a pair receives the full return when matched. a solitary individual receives a fraction $s$. in the model’s normalized units, with $S$ the supplied construction power and $B_c=2/s$, entry of matched depth $n$ on the specified resident branch requires both

$$
S>(n+3)(2n+3),\qquad B_c>n+3.
$$

the first constraint gives approximate square-root growth of depth with supply. the second can stop that growth at any supply. a bound derived from a coordination payoff ratio cannot be transferred to a ratio of predictive information without a model linking them.

### the value of remaining difficult to predict

in the separate host–observer model, the depth of a resident observer at an invasion-resistant equilibrium is bounded by $1/\varepsilon$ if every shallower observer earns at least fraction $\varepsilon$ of full return. granting eight per cent success only one level below the host had little effect in the high-supply runs. granting it at every shortfall reduced mean host depth from about 37 to 7.3.

the important quantity is what the best simpler competitor can still obtain. an escalation that protects a return may increase costs across the whole community. in the host model the external harvest was lower with parasites than without them.

the original host model priced new offspring at parental depth. correcting the expected cost to the child’s depth shifted the highest-supply mean from 37.13 to 36.88. the conclusion survived this correction. exact payment at each birth remains a stricter condition than balance on average.

*project*  [host and observer model](https://chatgpt.com/library?file_id=libfile_fde3_f-ac68812c1a4481919bdcc9b765a92ecf_b74174a332f481918b99b71171c94189&account_id=personal) · [coordination](https://chatgpt.com/library?file_id=libfile_fde3_f-6f9088777f488191a5fb09740c0564f6_b74174a332f481918b99b71171c94189&account_id=personal) · [coordination and reinvestment](https://chatgpt.com/library?file_id=libfile_fde3_f-7eb9de64118481918da8b4d0aa8974cf_b74174a332f481918b99b71171c94189&account_id=personal)

*literature*  [komarova (2010)](https://doi.org/10.1016/j.jtbi.2010.01.010) · [seoane (2023)](https://doi.org/10.1103/PhysRevE.108.044407)

## can protection renew an advantage?

the coordination model lets the payer, beneficiary and rival use the same public information. the sender increases the number of possible future settings. the receiver pays for the memory needed to distinguish them. each missing bit halves a reader’s probability of an exact match. an observation that reveals the future perfectly to a partner can remain difficult for a less capable rival to exploit.

### how an advantage is renewed

a matched extra bit protects half the return previously lost to incumbent observers at or below the old depth. when that saving exceeds the additional replacement cost, a matched pair can invade. observers then benefit from catching up. a new informational requirement arises even though the reward for a successful meeting has remained fixed.

all 16 main runs reached depth twelve. requiring density at least 0.5 in 90 per cent of the final 600 observations, fifteen sustained eleven and one sustained twelve. zero-bit pairs met the density threshold in 99.6 per cent of late observations. at the same supply, useful output averaged 19.90 with purchases disabled and 53.34 with them enabled. without observers, simple cooperation earned 77.17. the advantage of complexity is conditional on the ecology in which the comparison is made.

### can the process reverse?

a matched five-bit pair and a matched six-bit pair can each break even in the reference community. shortening only one component of the six-bit pair creates a deficit. allowing both components to change together makes return paths much more accessible. this isolates a cost of transition. the barrier also impedes ascent.

the tests of reversal held the community fixed and tracked surviving descendants. whether the acquired capacity persists after the initiating pressure is removed remains open. compare withdrawal of observers, reintroduction of simpler types and changes in partner assortment. separate dependence on a continuing reward from costly reorganization and loss of the earlier design.

when half the encounters were randomly mixed, four of six runs sustained zero depth and two sustained four. another member of the community can be a necessary part of the route to establishment. financing changes from all earnings and financing them from predictive gains both gave a median persistent depth of eleven. the general funding control can start from zero. funding only from gains attributable to prediction requires a seed. two rules can approach the same frontier while having very different conditions for entry.

*project*  [coordination](https://chatgpt.com/library?file_id=libfile_fde3_f-6f9088777f488191a5fb09740c0564f6_b74174a332f481918b99b71171c94189&account_id=personal) · [coordination and reinvestment](https://chatgpt.com/library?file_id=libfile_fde3_f-7eb9de64118481918da8b4d0aa8974cf_b74174a332f481918b99b71171c94189&account_id=personal)

*literature*  [komarova (2010)](https://doi.org/10.1016/j.jtbi.2010.01.010) · [seoane (2023)](https://doi.org/10.1103/PhysRevE.108.044407)

## when generality has a selective advantage

the thermodynamic hypothesis and the compression hypothesis make distinct predictions. the first requires that the additional work available through a better forecast justify its cost. the second requires that a refinement inform a disproportionately large number of additional forecasts. **a theory of increasing reach has to explain why these two properties occur together.**

### the distribution of returns over possible uses

in the moving-target model, let $p_{bt}$ be the chance of success at horizon $t$ with $b$ retained bits. let $F_t$ be the power available at that horizon after depletion by residents. in the model’s units a rare additional bit with cost $c$ can invade a break-even predecessor when

$$
\sum_t F_t(p_{b+1,t}-p_{bt})>c.
$$

a refinement earns nothing on horizons already predicted perfectly. it can earn something on uncertain horizons before any new forecast meets the chosen reliability standard. logarithmic growth in the bits needed for reliable extent therefore gives no automatic power law for payoff. that would require a law for the supply and frequency of uses.

at the same total supply of 100, changing the exponent in a supply profile proportional to $(t+1)^{-\alpha}$ from zero through 1, 1.5 and 2 gave largest surviving records of eight, seven, six and two bits. in a separate comparison, raising supply from 20 to 100 at exponent 1.5 raised the largest surviving record from three bits to six and its reach from 2.33 to 10.5 reliable times per bit. the median record stayed at two bits.

### a comparison that isolates reuse

when a single speed governs the targets, one bit can invade at the reference costs. with independently drawn speeds and the same individual forecast distributions, an upper bound on expected payoff excludes invasion by any record size under the tested conditions, even allowing occasional errors. revealing the target before the record is written removes the difference.

this identifies a circumstance in which generality itself can pay. future uses must be sufficiently diverse and uncertain at the time of investment, yet sufficiently related for one observation to serve many of them. the next test is whether the advantage survives the costs of acquiring the common rule, measuring the state and implementing the forecasts.

for a one-bit increase in observation depth, the priced ladder compares marginal harvest with average harvest per bit at positive depth. the reach criterion compares marginal coverage with average coverage per bit. under what distribution of rewards do the two tests agree?

*project*  [predictive reach](https://chatgpt.com/library?file_id=libfile_fde3_f-0527e044fc9481918ae5b06ec5a1da51_b74174a332f481918b99b71171c94189&account_id=personal)

*literature*  [bialek (2001)](https://doi.org/10.1162/089976601753195969) · [kawan (2018)](https://doi.org/10.1016/j.sysconle.2018.01.011) · [tishby (1999)](https://arxiv.org/abs/physics/0004057)

## from a viable system to a likely history

the constraints that permit sustained operation act on an existing system. the probability that the system will ever appear depends on how many feasible routes lead to it, how frequently they are attempted and how long the opportunity remains open.

### the difference is observable within a model

in the moving-target calculation a cue is retained with fidelity $f$ and independently replaced otherwise. at a positive equilibrium of systems without a record, the first bit has invasion growth $g_1=fm_0-c$, where $m_0$ is baseline cost and $c$ the additional cost per bit in the chosen units. for $m_0=1.1$ and $c=1$, entry requires $f>10/11$.

at $f=0.90$ the first step fails. introducing all types at once permits records up to six bits at the reference supply. a local limit on development can coexist with a substantially higher limit on operation. a brief surplus, a partnership or a change spanning several steps could separate the histories of initially similar environments.

### the time available to try

suppose independent candidates arrive at rate $\mu$ in a poisson process and establish with probability $s$ in a fixed environment. the probability of at least one successful arrival in an interval of length $T$ is

$$
1-\exp(-\mu s T).
$$

in a simple birth–death branching approximation with birth rate $\beta>0$ and death rate $\delta$, ultimate survival gives $s=\max(0,1-\delta/\beta)$. these assumptions illustrate what a probability statement requires. neither the rate of appearance of heritable systems nor their survival in changing finite communities has been derived.

for a planet, the relevant interval begins when the necessary conditions become available. earlier organisms may extend it, shorten it or bring it into existence. independent waiting times for a fixed series of stages would miss this dependence.

a useful distinction for comparing worlds is the probability that the process will enter a particular range of capabilities before the window closes, conditional on its current state. a distribution over attainable maxima alone would miss the time spent at each intervening limit.

*project*  [reinvestment checks](https://chatgpt.com/library?file_id=libfile_fde3_f-9019b03c39148191a67e46eaccaada4e_b74174a332f481918b99b71171c94189&account_id=personal) · [priced ladder](https://chatgpt.com/library?file_id=libfile_fde3_f-57aa47032aa08191b0ed8cd1e4e40e3d_b74174a332f481918b99b71171c94189&account_id=personal) · [predictive reach](https://chatgpt.com/library?file_id=libfile_fde3_f-0527e044fc9481918ae5b06ec5a1da51_b74174a332f481918b99b71171c94189&account_id=personal)

*literature*  [vasas (2010)](https://doi.org/10.1073/pnas.0912628107) · [mills (2025)](https://doi.org/10.1126/sciadv.ads5698) · [kipping (2020)](https://doi.org/10.1073/pnas.1921655117)


## origins, work and investment

*discussion index · the general thesis, the original paper and the conditions of entry*

| question | status | relationship or qualification | pages |
| --- | --- | --- | --- |
| **the general thesis** | hypothesis | prediction opens access to work that can finance further prediction. deriving the repeated opportunity is the main problem. | [1](#the-evolution-of-predictive-reach) · [4](#why-would-the-opportunity-recur) |
| **the four powers** | definition | total supply, blind access, access with a given budget and access with unrestricted prediction separate two kinds of unused power. | [2](#the-dependence-of-power-on-prediction) · [9](#the-two-limits-on-a-viable-system) |
| **necessity** | bound | compare the best feasible simpler designs. allow for direct reaction, advance readiness and waiting. | [7](#when-information-is-necessary) · [28](#from-thermodynamic-permission-to-selection) |
| **work in correlations** | bound | the joint free energy gives the limit per bit consumed. avoided dissipation needs a separate recovery mechanism. | [7](#when-information-is-necessary) · [27](#can-prediction-finance-its-own-improvement) |
| **cues and fuel** | bound | the task sets the information requirement. the energy scale comes from the fuel. ideal kelly growth is a special case. | [7](#when-information-is-necessary) · [31](#what-an-additional-observation-buys) |
| **the two ceilings** | condition | a return has a minimum information requirement and a maximum capacity it could support. the two bounds must be jointly attainable. | [3](#how-can-prediction-pay-for-further-prediction) · [9](#the-two-limits-on-a-viable-system) |
| **the july model** | model result | equal memory can support different amounts of prediction. the replacement threshold differs from the best reinvestment fraction. | [8](#the-reciprocal-constraint) · [27](#can-prediction-finance-its-own-improvement) |
| **startup finance** | calculation | first-cycle preparation, the seed source, mean flow, finite reserves and transfer rates all matter at different times. | [17](#what-constitutes-a-stage-of-development) · [27](#can-prediction-finance-its-own-improvement) |
| **entropy and entry** | correction | simple systems can equilibrate. they can also harvest steady flows. a prediction requires joint structure under stated conditions. | [10](#the-conditions-for-entry) · [28](#from-thermodynamic-permission-to-selection) |
| **origins of life** | open | determine how catalytic maintenance, inherited variation and a profitable forecast first coincide and survive loss. | [10](#the-conditions-for-entry) · [36](#from-a-viable-system-to-a-likely-history) |
| **a physical gate** | model result | persistence through an action delay can set a threshold. the power margin depends on the operating protocol. | [19](#which-ceilings-are-fundamental) · [28](#from-thermodynamic-permission-to-selection) |
| **selection** | distinction | a capability can spread through reproduction, grow within a lineage or do both. inheritance can transmit the design. | [8](#the-reciprocal-constraint) · [14](#the-direction-of-evolutionary-change) |
| **how likely is entry?** | open | a viable mature predictor can be inaccessible from simpler beginnings. opportunity duration and establishment determine frequency. | [3](#how-can-prediction-pay-for-further-prediction) · [36](#from-a-viable-system-to-a-likely-history) |
| **chemotaxis** | measurement | drift varies with the signal information rate. translating this curve to captured power requires more measurements. | [2](#the-dependence-of-power-on-prediction) · [24](#what-has-been-measured-in-living-systems) |
| **anticipatory regulation** | evidence | microbes can acquire or lose anticipatory responses. the origin of the next opportunity remains open. | [22](#the-prevalence-and-limits-of-intelligence) · [24](#what-has-been-measured-in-living-systems) |


## competition, recurrence and reach

*discussion index · the ladder, ecology and what would count as an advance*

| question | status | relationship or qualification | pages |
| --- | --- | --- | --- |
| **break-even** | model result | occupied combinations of resources cover replacement. the next untouched source must cover the increment in cost. | [29](#how-competition-changes-the-return) · [30](#displacement-coexistence-and-source-size) |
| **depletion** | test | vary only shared returns. the relative growth response depends on the copying rule. | [29](#how-competition-changes-the-return) · [30](#displacement-coexistence-and-source-size) |
| **coexistence** | model result | source order controls displacement. under random ordering of profitable sources, expected diversity grows logarithmically with depth. | [14](#the-direction-of-evolutionary-change) · [30](#displacement-coexistence-and-source-size) |
| **diminishing returns** | correction | concavity allows repeated refinements. a renewed positive marginal gain after a net optimum requires a changed premise. | [11](#deriving-recurrence) · [31](#what-an-additional-observation-buys) |
| **the stretched string** | model result | mixing windows, compressing a history and harvesting separate increments allow different possibilities. | [31](#what-an-additional-observation-buys) · [32](#how-exploitation-changes-predictability) |
| **two feedbacks** | hypothesis | separate funding the next improvement from changing the return to it. compare accessibility before and after exploitation. | [4](#why-would-the-opportunity-recur) · [12](#the-two-forms-of-autocatalysis) |
| **the ecological budget** | constraint | transfers cancel. exploitation can destroy structure. identify who finances a signal and whether a producer can withhold it. | [12](#the-two-forms-of-autocatalysis) · [32](#how-exploitation-changes-predictability) |
| **where information sits** | calculation | the best resident can predict more while total predictability falls. location in time and distribution over uses both matter. | [32](#how-exploitation-changes-predictability) · [35](#when-generality-has-a-selective-advantage) |
| **three advantages** | hypothesis | access can extend resource use. protection can escalate over a fixed prize. efficiency can finance either or favour less memory. | [13](#what-selects-for-greater-complexity) · [34](#can-protection-renew-an-advantage) |
| **cooperation and opacity** | model result | distinguish predictive and payoff ratios, partner availability, the solitary alternative and residual returns to shallow observers. | [33](#the-limits-of-escalation) · [34](#can-protection-renew-an-advantage) |
| **the moving frontier** | correction | the median can stay low while the mean rises. speed alone does not distinguish selection from neutral variation. | [14](#the-direction-of-evolutionary-change) · [34](#can-protection-renew-an-advantage) |
| **ratchets and jumps** | open | separate displacement, mutual dependence and impaired reversal. test loss of pressure, joint changes and waiting times. | [14](#the-direction-of-evolutionary-change) · [17](#what-constitutes-a-stage-of-development) |
| **what accumulates?** | open | separate information, extent, reach, duplication and abundance. test whether profitable changes raise coverage per bit. | [5](#why-should-each-bit-predict-more) · [15](#what-would-have-to-increase) |
| **major transitions** | comparison | changes in transmission, individuality and resource access can occur separately. | [17](#what-constitutes-a-stage-of-development) · [26](#what-would-distinguish-the-hypothesis) |
| **niche construction** | prediction | the proposed feedback raises the return to a further forecast at equal external supply. | [12](#the-two-forms-of-autocatalysis) · [26](#what-would-distinguish-the-hypothesis) |


## compression, limits and implications

*discussion index · the outer limits, comparative questions and standard of evidence*

| question | status | relationship or qualification | pages |
| --- | --- | --- | --- |
| **why models compress** | bound | shared structure allows reuse. future consequences determine which distinctions survive compression. | [15](#what-would-have-to-increase) · [16](#why-a-part-can-represent-a-larger-whole) |
| **why generality pays** | model result | a common law helps before the task is known. rapidly growing errors or independent disturbances limit the gain. | [5](#why-should-each-bit-predict-more) · [35](#when-generality-has-a-selective-advantage) |
| **knowledge beyond use** | hypothesis | a rule paid for locally can imply distant forecasts. ask which representations recur across unrelated tasks. | [16](#why-a-part-can-represent-a-larger-whole) · [21](#a-boundary-a-model-and-a-prediction) |
| **successive media** | hypothesis | genes, nervous systems and shared archives change the cost, lifetime and rate of updating a representation. | [17](#what-constitutes-a-stage-of-development) · [18](#energy-return-and-the-cost-of-replacement) |
| **stages and barriers** | condition | a local optimum, an unaffordable transition and an absolute ceiling make different claims about the same observed plateau. | [6](#what-determines-the-course-of-development) · [17](#what-constitutes-a-stage-of-development) |
| **scale and continuation** | bound | capacity must finance its own replacement. an indefinite sequence also needs usable gradients and attainable improvements. | [18](#energy-return-and-the-cost-of-replacement) · [19](#which-ceilings-are-fundamental) |
| **extreme storage** | correction | an entropy maximum, stable storage and accessible information have different conditions. a barrier height gives no universal bits per atom. | [19](#which-ceilings-are-fundamental) · [20](#density-recovery-and-representation) |
| **black holes** | open | distinguish area, volume, recovery in principle, decoding by a deadline and relevance to an external future. | [20](#density-recovery-and-representation) · [21](#a-boundary-a-model-and-a-prediction) |
| **holography and scale** | analogy | boundary sufficiency is precise in certain models. self-similarity and a general drive to self-model remain separate conjectures. | [16](#why-a-part-can-represent-a-larger-whole) · [21](#a-boundary-a-model-and-a-prediction) |
| **earth and frequency** | open | distinguish conditions for life, entry into cumulative prediction and transferable intelligence. account for the time available to each. | [22](#the-prevalence-and-limits-of-intelligence) · [36](#from-a-viable-system-to-a-likely-history) |
| **developmental limits** | open | compare limits from power, heat, information, causal distance and viable paths without imposing a scale of civilizations. | [18](#energy-return-and-the-cost-of-replacement) · [22](#the-prevalence-and-limits-of-intelligence) |
| **distinct predictions** | hypothesis | equal initial returns can lead to different histories. the value of generality depends on when its uses become known. | [23](#what-the-existing-work-leaves-open) · [26](#what-would-distinguish-the-hypothesis) |
| **order of inquiry** | direction | ask what requires prediction, how one advance enables another and when their recurrence extends reach. | [25](#an-order-of-inquiry) · [26](#what-would-distinguish-the-hypothesis) |
| **free energy principle** | comparison | a markov blanket gives conditional independence. inference, useful work and growth of reach each need more. | [21](#a-boundary-a-model-and-a-prediction) · [26](#what-would-distinguish-the-hypothesis) |
| **energy return** | conditional identity | the lifetime return is eroi under the stated boundary. the reinvested share determines replacement. | [8](#the-reciprocal-constraint) · [18](#energy-return-and-the-cost-of-replacement) |
