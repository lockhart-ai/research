# the evolution of predictive reach

*research plan for jared lockhart · 17 december 2026 · [reference index](https://chatgpt.com/library?file_id=libfile_fde3_f-8319e8549ef88191a510d3d4a39b811e_b74174a332f481918b99b71171c94189&account_id=personal)*

### the general thesis

the accumulation of environmental predictive information may be understood as a recurrent thermodynamic process in which the capacity to access free energy constrains the development of informational complexity, and informational complexity reciprocally constrains the capacity to access free energy.

where additional predictive information permits access to previously inaccessible free energy sufficient to finance its acquisition and maintenance, these reciprocal constraints permit an autocatalytic process of development. part of the return earned by an existing predictive capability can increase the probability that a more capable one develops.

successive limits arise as the opportunities accessible to existing capabilities are exhausted. further expansion may then require a representation of the environment that distinguishes more possibilities, anticipates them earlier or applies across a wider range of conditions.

the extent of this process depends on the structure and supply of environmental free energy, the physical costs of information processing, and the accessibility of transitions between successive capabilities.

### the problem of recurrence

**the central theoretical challenge is to derive the recurrence itself.** the ladder demonstrates what happens when the relationship between prediction and access is supplied repeatedly. we want to identify classes of physical environments in which that relationship arises repeatedly from their own dynamics and the activity of the systems exploiting them.

we hypothesize that competition under these conditions tends to raise the maximum predictive capability sustained by any lineage, even while the typical individual remains simple. a stronger conjecture concerns *predictive reach*, the extent of the environment that can be predicted per bit retained. why should the regularities that make extensive prediction economical also govern access to free energy?

### scope

if these relationships recur across different physical implementations, genetic adaptation, nervous systems, technological civilizations and subsequent forms of organization become possible realizations of the same process. the task is to establish when it begins, why it continues and what sets its limits.

**contents**

[formulation](#the-dependence-of-power-on-prediction) · [emergence](#the-conditions-for-entry) · [competition](#how-competition-changes-the-return) · [recurrence](#deriving-recurrence) · [predictive reach](#what-would-have-to-increase) · [limits](#what-constitutes-a-stage-of-development) · [intelligence](#the-prevalence-and-limits-of-intelligence) · [tests](#what-a-general-theory-must-establish)

## the dependence of power on prediction

**given a physical environment, how much of its available free energy is accessible to a system of a given predictive capacity?**

fix the boundary, the means of sensing and acting, the decision interval and the competing population. let $Y$ denote the external conditions that determine the return and $M$ the physical record at the time of commitment. for this comparison the action cannot change $Y$.

the maximum gross power accessible with at most $I$ predictive bits per decision is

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

$P^*(\infty)-P^*(0)$ is the entire gain in gross access that prediction could confer under these constraints. $P^*(\infty)-P^*(I)$ is the part still unexploited at the present information budget. $P_{\mathrm{available}}-P^*(\infty)$ remains inaccessible even if the information budget is relaxed without limit.

two environments can therefore supply the same power and differ throughout the range of returns to prediction. what matters for the development of prediction is how the supply is distributed over informational requirements, relative to the physical capabilities of the systems being compared.

*project*  [information and work](https://chatgpt.com/library?file_id=libfile_fde3_f-caca4d5d7f8c8191a9affb6efc436c5e_b74174a332f481918b99b71171c94189&account_id=personal) · [predictive reach](https://chatgpt.com/library?file_id=libfile_fde3_f-0527e044fc9481918ae5b06ec5a1da51_b74174a332f481918b99b71171c94189&account_id=personal)

*literature*  [boyd (2017)](https://doi.org/10.1007/s10955-017-1776-0) · [still (2020)](https://doi.org/10.1103/PhysRevLett.124.050601) · [moffett (2022)](https://doi.org/10.1103/PhysRevE.105.014403)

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

the fuel is the correlation itself. preparing it belongs in the full work account.

### when a cue gives access to a separate source

let $A$ be an action chosen from the record alone, with independent randomization allowed. for a fixed state distribution, action set and payoff function $u$, rate–distortion theory gives the minimum information required to earn an expected return of at least $g$.

$$
I(M;Y)\ge I(A;Y)\ge \inf_{q(a\mid y)\,:\,\mathbb E_q[u(Y,A)]\ge g} I_q(A;Y).
$$

the first inequality follows because an action derived from the record cannot contain more information about the future than the record does. a noisy cue may prevent attainment of the bound.

here one bit can determine access to a macroscopic fuel supply. the source sets the energy scale. the conversion to reproductive advantage requires a separate growth model. in kelly’s ideal betting problem the increase in optimal expected logarithmic growth equals the information provided by the cue, in matching units.

*project*  [information and work](https://chatgpt.com/library?file_id=libfile_fde3_f-caca4d5d7f8c8191a9affb6efc436c5e_b74174a332f481918b99b71171c94189&account_id=personal)

*literature*  [parrondo (2015)](https://doi.org/10.1038/nphys3230) · [shannon (1959)](https://cir.nii.ac.jp/crid/1570572700678969856?lang=en) · [kelly (1956)](https://doi.org/10.1002/j.1538-7305.1956.tb03809.x) · [moffett (2022)](https://doi.org/10.1103/PhysRevE.105.014403)

## the reciprocal constraint

**how much predictive capacity can be sustained by the power a system can capture?** the inverse of the power curve tells us how much information a return requires. establishing how much information it can support also requires a physical account of costs and retention.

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

selection can increase the abundance of a predictor that already exists. construction changes what can exist next. a surplus that produces more copies may increase the number of trials available to evolution. a surplus that pays the cost of a previously unaffordable change can expand the set of possible trials. only the second explanation requires the gain to finance the change itself.

*project*  [july manuscript](https://chatgpt.com/library?file_id=libfile_fde3_f-f0b7c8a674588191897e70e52b8f725e_b74174a332f481918b99b71171c94189&account_id=personal) · [reinvestment checks](https://chatgpt.com/library?file_id=libfile_fde3_f-9019b03c39148191a67e46eaccaada4e_b74174a332f481918b99b71171c94189&account_id=personal)

*literature*  [still (2012)](https://doi.org/10.1103/PhysRevLett.109.120604) · [price (1970)](https://doi.org/10.1038/227520a0) · [england (2013)](https://doi.org/10.1063/1.4818538)

## the conditions for entry

there is no general minimum informational complexity required for a system to reach maximum entropy. arbitrarily many independent, energetically equivalent binary degrees of freedom can approach their uniform equilibrium by thermal mixing alone.

### the implication runs in the other direction

a system that predicts its surroundings must participate in a joint statistical structure. let $X$ be the present external state, $M$ a record and $Y$ a future condition. suppose $X$ accounts for all dependence of $Y$ on $M$. for finite alphabets of sizes $d_M,d_X$ with every pair allowed,

$$
\log_2(d_Md_X)-H(M,X)\ \ge\ I(M;X)\ \ge\ I(M;Y).
$$

the joint entropy must fall short of the unconstrained maximum by at least the predictive information held. either marginal can remain maximally uncertain. the relation specifies structure required by prediction. the energetic cost of maintaining that structure depends on the interactions and physical implementation.

### from a physical correlation to cumulative change

a state that responds to a persistent environment can carry information about its future before that information has any use. the first thermodynamic question is whether enough of the correlation survives until an action can exploit it. in our ideal two-temperature spring model, a positive cycle return is possible precisely when the squared persistence of the best accessible mode exceeds the cold-to-hot temperature ratio, with unrestricted mode access and ideal control. the threshold concerns persistence relative to cost. it supplies no universal first number of bits.

a cumulative evolutionary account additionally requires a means of persistence, a source of heritable variation and a return that affects which variants persist. catalytic closure is a candidate for the first condition. a network that restores the same composition after every disturbance can maintain itself while transmitting very little variation.

### the origin problem

a capability that pays for its replacement once present can remain absent indefinitely. the first working arrangement must be financed by a prior process, a reserve, or components that already serve another function. the question is which classes of driven systems generate such precursors often enough for profitable prediction to become established before the opportunity disappears.

*project*  [predictive reach](https://chatgpt.com/library?file_id=libfile_fde3_f-0527e044fc9481918ae5b06ec5a1da51_b74174a332f481918b99b71171c94189&account_id=personal)

*literature*  [kauffman (1986)](https://doi.org/10.1016/S0022-5193(86)80047-9) · [eigen (1971)](https://doi.org/10.1007/BF00623322) · [vasas (2010)](https://doi.org/10.1073/pnas.0912628107) · [barato (2013)](https://doi.org/10.1103/PhysRevE.87.042104)

## how competition changes the return

the proposed direction of selection arises from a difference between the returns to exploiting an occupied source more intensively and the returns to acquiring access to an unoccupied one. depletion can reduce the first while leaving the second intact. whether the difference favours a more capable system depends on how power is converted into descendants.

### what the ladder establishes

in the nested ladder, capacity is heritable and usable power after upkeep finances copying. type $k$ uses the first $k$ sources. each unit of capacity costs $c$ in upkeep power and $e$ in construction work per copy. at turnover rate $d$, its replacement requirement is $u=c+ed$. at equilibrium a resident earns exactly enough to cover upkeep and replacement. a rare successor shares those returns and adds one untouched source of power $S_{k+1}$ per consumer.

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

## deriving recurrence

**why should the conditions that once made additional prediction profitable arise again after a system has exploited them?** this question separates a theory of the value of information from a theory of its cumulative development.

### the restriction imposed by a fixed task

hold the distribution of environmental states, available actions and payoffs fixed. when strategies can be mixed freely and the budget is mutual information, optimal expected payoff is concave in that budget. a mixture can always attain the average payoff of its components using at most their average information.

a single task can reward many successive improvements. with convex costs, once the marginal net return becomes nonpositive, increasing the information budget alone cannot make it positive again. renewed profitability requires some change in the problem or a failure of these assumptions.

the stretched string over our harvest curves is the corresponding optimum for mixtures of fixed observation windows at a given average depth. a physical system restricted to a single window may face jumps in performance. the distinction can determine whether intermediate forms are viable.

### two possible origins of a sequence

a **common physical regularity** can generate many distinct opportunities without a separate rule for each one. in the constant-velocity model, the same law of motion makes progressively more distant events predictable as the precision of one observation improves. the sequence of information requirements follows from the growth of forecast error. the supply and value of occasions to act are still given.

alternatively, **exploitation can alter the requirements of subsequent access**. activity changes which gradients remain, when they occur and which regularities predict them. the next profitable distinction can then depend on the preceding population’s behaviour.

### what a static power curve leaves out

two environments could have identical initial accessibility curves. in one, the simplest consumer depletes the common resource from which a more capable consumer would also have to earn its return. in the other, the additional opportunities remain intact. the same initial relationship between power and prediction then permits different histories.

the dynamic question is how realizing a return today changes the entire curve of returns available tomorrow, from $P^*_{\mathcal E}(I)$ to $P^*_{\mathcal E'}(I)$, where $\mathcal E'$ is the environment left by exploitation.

*project*  [priced ladder](https://chatgpt.com/library?file_id=libfile_fde3_f-57aa47032aa08191b0ed8cd1e4e40e3d_b74174a332f481918b99b71171c94189&account_id=personal) · [information and work](https://chatgpt.com/library?file_id=libfile_fde3_f-caca4d5d7f8c8191a9affb6efc436c5e_b74174a332f481918b99b71171c94189&account_id=personal) · [predictive reach](https://chatgpt.com/library?file_id=libfile_fde3_f-0527e044fc9481918ae5b06ec5a1da51_b74174a332f481918b99b71171c94189&account_id=personal)

*literature*  [shannon (1959)](https://cir.nii.ac.jp/crid/1570572700678969856?lang=en) · [marzen (2016)](https://doi.org/10.1007/s10955-016-1520-1)

## the two forms of autocatalysis

a predictive system can make another advance more likely in two distinguishable ways. it can increase the resources available to construct a further capability, or it can change the environment so that possessing that capability becomes more valuable. the first feedback changes what the system can afford. the second changes what is worth acquiring.

### the ecological condition

for two fixed information budgets $I_1>I_0$, define the gross advantage of the larger budget in environment $\mathcal E$ by

$$
D(\mathcal E)=P^*_{\mathcal E}(I_1)-P^*_{\mathcal E}(I_0).
$$

compare the environment produced by an earlier population’s activity with a matched alternative in which the relevant effect of that activity is removed. hold external supply, physical capabilities and decision times fixed. one test for ecological amplification is

$$
D(\mathcal E_{\mathrm{modified}})>D(\mathcal E_{\mathrm{control}}).
$$

a loss of access by the simpler system alone can produce this inequality. an increase in relative advantage therefore needs to be interpreted alongside absolute returns. the stronger claim requires showing that a new portion of the external supply becomes accessible and that its return can cover the additional costs.

### one energy budget

organisms can leave chemical free energy unexploited, spend work creating structure or generate cues that reveal an independent supply. a resource transferred from one organism to another enters the system-wide account only once. for a common reference temperature $T_0$, the exergy balance is

$$
P_{\mathrm{in}}=P_{\mathrm{out}}+T_0\dot S_{\mathrm{generated}}+\frac{d\mathcal B_{\mathrm{stored}}}{dt}.
$$

the terms on the right are outgoing available power, work potential destroyed by entropy production and the rate of storage. internal transfers cancel. drawing down reserves can support temporary expansion. harvesting can also eliminate the very correlations that would make a later prediction useful.

**the ecological conjecture concerns the renewal of opportunities for prediction within a constrained supply of work.** the beneficiary may belong to another lineage. a feedback in the development of the entire community can be a cost to the population that initiated it.

*project*  [priced ladder](https://chatgpt.com/library?file_id=libfile_fde3_f-57aa47032aa08191b0ed8cd1e4e40e3d_b74174a332f481918b99b71171c94189&account_id=personal) · [coordination and reinvestment](https://chatgpt.com/library?file_id=libfile_fde3_f-7eb9de64118481918da8b4d0aa8974cf_b74174a332f481918b99b71171c94189&account_id=personal) · [information and work](https://chatgpt.com/library?file_id=libfile_fde3_f-caca4d5d7f8c8191a9affb6efc436c5e_b74174a332f481918b99b71171c94189&account_id=personal)

*literature*  [boyd (2017)](https://doi.org/10.1007/s10955-017-1776-0) · [seoane (2018)](https://doi.org/10.1098/rsos.172221)

## what selects for greater complexity?

a change in the net return to prediction can have three different physical origins. the distinction determines what an increase in predictive complexity would allow us to infer about the development of the system.

### access to previously inaccessible work

access is our leading explanation for expansion. the additional distinction allows a system to capture work that the best simpler strategy could not profitably obtain. the strongest evidence would establish both the informational requirement of that return and an increase in the range of resources the system can exploit.

### protection of an existing return

loss avoidance can select for increasingly elaborate prediction while the gross value of the resource remains fixed. in the coordination model, the partners must keep their actions predictable to each other while making interception more difficult. unconstrained randomization would destroy coordination. a better observer can renew the advantage of another refinement.

the benefits of cooperation and the residual success of a simpler observer place separate limits on this process. in the matched-pair model the required supply grows approximately quadratically with depth until the advantage of cooperation over solitary action limits further gains. in a separate model, if every shallower observer obtains at least a fraction $\varepsilon>0$ of full return, the deepest resident observer at an invasion-resistant equilibrium is bounded by $1/\varepsilon$ in the model’s units. neither scaling is a general law of complexity.

### efficiency and financing

when the same outcome can be achieved with less dissipation, the saving can fund construction, maintenance or more copies. at a fixed task, efficiency can favour a smaller representation. the original manuscript establishes a route from savings to predictive refinement at fixed memory. establishing a tendency toward larger or more general representations requires an additional argument.

the distinction matters for interpreting the simulations. in the coordination runs, a rule that financed changes from all earnings reached the same median persistent depth of eleven bits as one restricted to the gains from prediction. the narrower financing mechanism was sufficient in that setting. the similar result under general financing weakens the claim that it was essential.

*project*  [july manuscript](https://chatgpt.com/library?file_id=libfile_fde3_f-f0b7c8a674588191897e70e52b8f725e_b74174a332f481918b99b71171c94189&account_id=personal) · [ladder of gradients](https://chatgpt.com/library?file_id=libfile_fde3_f-a222e38379a081918f2984487830b937_b74174a332f481918b99b71171c94189&account_id=personal) · [host and observer model](https://chatgpt.com/library?file_id=libfile_fde3_f-ac68812c1a4481919bdcc9b765a92ecf_b74174a332f481918b99b71171c94189&account_id=personal) · [coordination and reinvestment](https://chatgpt.com/library?file_id=libfile_fde3_f-7eb9de64118481918da8b4d0aa8974cf_b74174a332f481918b99b71171c94189&account_id=personal)

*literature*  [still (2012)](https://doi.org/10.1103/PhysRevLett.109.120604) · [seoane (2023)](https://doi.org/10.1103/PhysRevE.108.044407)

## the direction of evolutionary change

the proposed tendency concerns the greatest predictive capability that can be sustained in a population. new opportunities can support a small number of highly capable systems while most individuals continue to occupy niches that reward simplicity. in one numerical comparison, increasing supply fivefold raised the largest persistent record from three bits to six while the median remained at two. the size of a record and the extent of its predictions must still be measured separately.

### a directional tendency needs a comparison

define the frontier as the greatest value maintained above a specified abundance for a specified interval. report the current frontier, mean and median separately. a maximum over the entire previous history cannot record a decline.

a neutral branching population can generate an approximately linear advance in its most extreme member. in the ladder, favourable changes can instead yield a frontier proportional to the square root of time if each successive type takes proportionally longer to establish. **the evidence for direction is the change in the persistent frontier attributable to the predictive advantage.** the comparison must account for population size, variation, turnover and elapsed time.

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

independent targets allow at most $B$ bits of summed predictive information. shared structure permits the sum to exceed the capacity of the record. for unit-weight targets that each require at least $\delta$ bits to meet the forecast standard, this gives $L\delta\le B+C(Y)$. the repeated use of one piece of information cannot be counted again as independent thermodynamic fuel.

### the comparison has to be physical

fix the targets, spatial and temporal resolution, acceptable error and improvement over an observer without the record. report distinct domains separately unless their weights have a physical justification. a learned rule, a clock or an external archive may carry most of the relevant information. count that capacity or state what is supplied in common. a change in the accounting boundary can otherwise appear as an increase in reach.

*project*  [predictive reach](https://chatgpt.com/library?file_id=libfile_fde3_f-0527e044fc9481918ae5b06ec5a1da51_b74174a332f481918b99b71171c94189&account_id=personal)

*literature*  [bialek (2001)](https://doi.org/10.1162/089976601753195969) · [tishby (1999)](https://arxiv.org/abs/physics/0004057) · [shalizi (2001)](https://doi.org/10.1023/A:1010388907793)

## why a part can represent a larger whole

a large environment can have relatively few distinctions that matter to a given set of futures. two histories that imply exactly the same distribution of those futures can be represented by the same state without predictive loss. when the number of distinct forecast distributions is finite, that number gives the fewest states an exact deterministic representation needs.

**the regularities of the environment determine what can be compressed. the consequences of error determine what is worth preserving. the cost of representation supplies a reason to discard the rest.**

### when knowledge can grow faster than memory

in the constant-velocity model, position at time $t$ is $(t+1)v$ for a speed $v$ between zero and one. with an error tolerance of half a unit, a $B$-bit record of speed guarantees accuracy through $2^B-1$ future times, up to the supplied horizon. the number of bits required grows only logarithmically in the extent. if uncertainty instead doubles at every step, the same budget covers only $B$ steps. both laws of motion have short descriptions. sensitivity to what remains unknown determines how far the description can be used.

suppose the required time is revealed after encoding. six bits guarantee a correct answer through 63 times when the targets share one speed and only three when their speeds are independent, with each individual task unchanged. announcing the time before encoding eliminates this advantage. **a general representation has particular value when it must be acquired before its future use is known.**

### why knowledge can extend beyond action

a small subset of profitable applications can support the acquisition of a regularity whose other implications have little bearing on survival. the range of phenomena a system can predict can then extend far beyond the range it can physically influence. this offers a possible connection between selection for local returns and the development of general knowledge.

a further question is whether systems rewarded for very different tasks converge on the same internal distinctions. convergence across tasks would provide evidence that the organization of the representations reflects enduring structure in the environment. self-similarity would require the additional result that specified relations persist across changes of scale.

*project*  [predictive reach](https://chatgpt.com/library?file_id=libfile_fde3_f-0527e044fc9481918ae5b06ec5a1da51_b74174a332f481918b99b71171c94189&account_id=personal)

*literature*  [shalizi (2001)](https://doi.org/10.1023/A:1010388907793) · [marzen (2016)](https://doi.org/10.1007/s10955-016-1520-1) · [kawan (2018)](https://doi.org/10.1016/j.sysconle.2018.01.011) · [koch-janusz (2018)](https://doi.org/10.1038/s41567-018-0081-4)

## what constitutes a stage of development?

a stage can be defined by the set of opportunities accessible under an existing organization of sensing, prediction and action. within that set, expansion may proceed by increasing the number or scale of existing systems. a transition becomes necessary when further access depends on changing the organization itself.

### a local ceiling

a local ceiling occurs when the existing organization has exhausted the profitable changes available to it. a more precise representation, a longer predictive horizon or a different means of acting may extend the accessible range. where a change in physical design alone suffices, the proposed informational explanation has to be narrowed.

### a transition barrier

a successor can be fully capable of sustaining itself while its construction exceeds the resources available to every viable precursor. suppose a candidate transition has cumulative expenditure $K(t)$ and cumulative receipts available for construction $G(t)$, after essential commitments. the least initial reserve needed to avoid a deficit along this particular route is

$$
E_{\mathrm{bridge}}=\max_{0\le t\le T}\big[K(t)-G(t)\big]_+.
$$

this is an accounting condition for an ideal store with no borrowing and no limit on discharge rate. it identifies what a comparison of final power balances omits. the minimum over feasible routes can fall when intermediate capabilities have independent uses, partners share costs or components can be repurposed.

### changes in the medium of prediction

genes, nervous systems and externally maintained records differ in how rapidly a representation can be revised, how long it survives and how many users can recover the cost of acquiring it. a change in any of these properties can make a formerly inaccessible prediction economical. each medium can depend on capabilities developed under the preceding one.

the general hypothesis is that successive stages arise when the organization which enabled a period of expansion becomes the constraint on further expansion. what changes at a transition, its position in a history and whether a transition is possible at all should follow from the constraints. no fixed sequence of biological or technological stages is assumed.

*project*  [reinvestment checks](https://chatgpt.com/library?file_id=libfile_fde3_f-9019b03c39148191a67e46eaccaada4e_b74174a332f481918b99b71171c94189&account_id=personal) · [priced ladder](https://chatgpt.com/library?file_id=libfile_fde3_f-57aa47032aa08191b0ed8cd1e4e40e3d_b74174a332f481918b99b71171c94189&account_id=personal) · [predictive reach](https://chatgpt.com/library?file_id=libfile_fde3_f-0527e044fc9481918ae5b06ec5a1da51_b74174a332f481918b99b71171c94189&account_id=personal)

*literature*  [tottori (2025)](https://doi.org/10.1103/nz4j-tyv1) · [knoll (2000)](https://doi.org/10.1666/0094-8373(2000)26%5B1:DITHOL%5D2.0.CO%3B2)

## the physical limits of accumulation

a finite supply of power places a finite ceiling on a capability if the minimum continuing power required by every admissible implementation eventually exceeds that supply. to apply this argument to predictive reach, we would need a lower bound on the cost of sustaining a given reach at a specified accuracy, lifetime and response time. a cost per memory slot in one model establishes a limit for that architecture.

### different quantities have different extremes

the entropy of a physical system, its capacity to store distinguishable messages, the information recoverable by a reader and the information those messages convey about an external future are different quantities. a uniformly random register can store a perfectly readable random message. independent errors can destroy its relation to the message while leaving its marginal entropy unchanged at the maximum.

the entropy associated with a black-hole horizon scales with its area. gravitational collapse can produce an enormous entropy without passing through a sequence of progressively more capable predictors. even if information about an input is preserved in the radiation of an evaporating black hole, recovery by a specified observer with a finite budget and a deadline is a further condition.

### the relevant extremal question

for a fixed volume, energy, error tolerance and lifetime, how much information can a physical system reliably make available to a reader by a specified time? how much can that information tell the reader about a specified environment? maximizing one quantity need not maximize the other. erasure work, stability against thermal fluctuations and ongoing repair power enter these limits differently.

a boundary can sometimes retain all the dependence relevant to an exterior observer. the shared question with holographic representations is which distinctions can be recovered from a smaller description. a predictive model may discard every distinction irrelevant to the chosen future. an equivalence with holographic reconstruction would require a precise correspondence between what each representation preserves.

a sequence of temporary ceilings could extend through the entire history of life on a planet. indefinite expansion would additionally require a continuing supply of exploitable structure and a cost of using it compatible with the remaining power. as gradients decline, the ability to update or use a record may disappear well before the record itself.

*project*  [predictive reach](https://chatgpt.com/library?file_id=libfile_fde3_f-0527e044fc9481918ae5b06ec5a1da51_b74174a332f481918b99b71171c94189&account_id=personal)

*literature*  [landauer (1961)](https://doi.org/10.1147/rd.53.0183) · [bekenstein (1973)](https://doi.org/10.1103/PhysRevD.7.2333) · [bousso (2002)](https://doi.org/10.1103/RevModPhys.74.825) · [hayden (2007)](https://doi.org/10.1088/1126-6708/2007/09/120) · [lloyd (2000)](https://doi.org/10.1038/35023282)

## the prevalence and limits of intelligence

**the conditions under which an environment can sustain intelligence may differ substantially from the conditions under which intelligence is likely to develop in it.**

a large supply of power accessible to simple systems can support abundant life while offering little additional return to more general prediction. another environment can offer very large returns to an advanced predictor while supplying too little to each of the intermediate forms required to produce one. total supply gives little indication of which history is likely.

### what earth can establish

earth supplies one realized path through the space of possible transitions. the empirical task is to identify when a new return first became physically available, when a system capable of exploiting it became attainable, and how long establishment took thereafter. a long interval between two developments can reflect the time required for the environment to change, including changes caused by earlier life.

we need separate estimates for the emergence of life, the onset of cumulative prediction given life, and the development of intelligence given cumulative prediction. a possible criterion for the last transition is transfer of a representation to genuinely new tasks. high reach within one family of tasks alone cannot establish general intelligence.

### the upper limit of development

a classification by power consumption describes the scale reached. a theory of development must explain whether a sequence of viable changes connects two scales. some increases in power can be achieved by replicating existing machinery. others may require longer anticipation, distributed control or a way to share knowledge across distances that impose significant delays.

at either scale, can a system command enough work, soon enough, to acquire the capability required for further access? heat rejection, transport, communication time and the duration of supply can rule out particular transitions even for a highly informed system.

physical bounds can exclude histories and identify environments in which a proposed path is possible. estimating frequencies additionally requires a distribution of environments, rates of innovation and establishment, and an account of the selection implicit in observing a world on which observers arose.

*project*  [predictive reach](https://chatgpt.com/library?file_id=libfile_fde3_f-0527e044fc9481918ae5b06ec5a1da51_b74174a332f481918b99b71171c94189&account_id=personal)

*literature*  [mills (2025)](https://doi.org/10.1126/sciadv.ads5698) · [kipping (2020)](https://doi.org/10.1073/pnas.1921655117) · [wright (2023)](https://doi.org/10.3847/1538-4357/acf44f) · [balbi (2025)](https://doi.org/10.1089/ast.2024.0082) · [kardashev (1964)](https://adsabs.harvard.edu/pdf/1964SvA.....8..217K.pdf)

## what a general theory must establish

the principal result we seek is a condition on the dynamics of an environment, specified independently of the capabilities that eventually evolve in it, under which profitable increases in predictive information recur. a condition that assigns a profitable resource to every successive capability has already assumed the relationship we wish to explain.

### the first demonstration

start from a specified physical process supplying usable free energy. derive which observations make that supply accessible under competing policies, including the best alternative that requires less prediction. allow exploitation to change the process. determine whether the resulting environment again rewards a predictive distinction that the established population lacks.

one proposed test lets a population’s activity alter the timing of a resource used by another. replay the output with the predictive relation preserved and disrupted, matching power, resource amounts and operating costs. separately vary whether gains from prediction can fund construction. the two comparisons distinguish a change in the value of the next capability from a change in the means of acquiring it.

a second profitable transition made possible by the first would establish one case of recurrence. for a specified class of environments, let $N(T)$ count successive, causally connected advances established by time $T$. the general target is to bound $\Pr[N(T)\ge n]$ from properties of the initial environment, its dynamics and the process generating variants. a long sequence imposed through the resource schedule would supply no such explanation.

### the standard of inference

**possibility** requires a physically consistent realization. **accessibility** requires a viable route from a specified simpler state. **probability** requires a distribution of starting conditions, a process generating alternatives and a finite interval over which the outcome is assessed. the same distinction applies to entry, to every subsequent transition and to the ultimate extent of development.

the theory of predictive reach has an additional obligation. it must explain why the improvements that open access to further work also tend to extend the range of environmental conditions predicted per unit of retained information. if only the first relationship recurs, the result would explain the accumulation of predictive information while leaving the growth of general knowledge an independent problem.

*project*  [short charter](https://chatgpt.com/library?file_id=libfile_fde3_f-10def802d0ec8191b816aacbbd483c09_b74174a332f481918b99b71171c94189&account_id=personal) · [ladder of gradients](https://chatgpt.com/library?file_id=libfile_fde3_f-a222e38379a081918f2984487830b937_b74174a332f481918b99b71171c94189&account_id=personal) · [coordination and reinvestment](https://chatgpt.com/library?file_id=libfile_fde3_f-7eb9de64118481918da8b4d0aa8974cf_b74174a332f481918b99b71171c94189&account_id=personal) · [predictive reach](https://chatgpt.com/library?file_id=libfile_fde3_f-0527e044fc9481918ae5b06ec5a1da51_b74174a332f481918b99b71171c94189&account_id=personal)

*literature*  [kolchinsky (2018)](https://doi.org/10.1098/rsfs.2018.0041) · [woelfle (2004)](https://doi.org/10.1016/j.cub.2004.08.023) · [chen (2026)](https://doi.org/10.1140/epjs/s11734-026-02382-z)
