# The target

**Draft for agreement. Not adopted.** Revision 2, after independent review.

One page. It formalises only the root hypothesis: a rising informational
measure. Existing models are scored against it, and then we iterate. The
owner's words govern (`FUNDAMENTAL-QUESTION.md`):

> Under what conditions does the dissipation of free energy give rise to the progressive accumulation of predictive information within localized physical structures?

> The only thing I want to show is that in a driven kinetic thermodynamic system that supports encoding information about the environment in subsystems, there is a way to show that that environmental information quantity can increase naturally so if you play such a system forward you see rising quantities of encoded environmental information.

## The measure

In a driven system whose rules are independent of the score, for a
structure $u$ at time $t$:

$$I_u(t) \;=\; I\big(R^u_t\,;\,Y^u_{t+\tau}\big) \quad\text{bits}$$

- $R^u_t$ is the physical record present in the structure now. Not its
  history, and not anything an observer remembers about it.
- $Y^u_{t+\tau}$ is a specified outcome in its environment at a fixed lead
  $\tau > 0$.

In words: how many bits the structure's present state tells you about what
its environment does next (the predictive information of Still et al.
2012).

Declared before any run: what counts as a structure and its boundary; the
outcome $Y$ and the lead; and which structures in different runs count as
the same type. Each type is scored on histories held out from the run.
Where structures leave traces in their surroundings, the structure, the
trace and the pair are measured separately and never added.

## The summary over structures

At each census, take the highest level held by at least 1% of eligible
structures. Over a window $W$, $M(W)$ is the lowest such level at any
census in the window: what the population sustained throughout, whichever
structures held it. The median is reported beside it.

## The hypothesis

Before running, fix two successive windows $W_1, W_2$ after the system has
settled, and a margin $\delta > 0$. The starting level need not be zero,
so long as there is room to rise.

$$\Delta M \;=\; M(W_2) - M(W_1) \;\ge\; \delta$$

That is **one advance**. It is the first milestone. **Progression** is at
least two advances in succession, none arranged by hand.

## Two verdicts for every model

| Verdict | Test |
| --- | --- |
| **Did the information rise?** | $\Delta M \ge \delta$ |
| **Did it rise beyond the controls?** | $\Delta M - \max(0,\ \Delta M_{\text{fixed}},\ \Delta M_{\text{neutral}}) \ge \delta$, judged with its uncertainty, on the model's own task and on a common reference task |

The two controls:

- **Fixed.** The same run scored for a structure whose response is held
  as it was at the start. It shows how much of a rise is the environment
  changing. An unchanged structure that copies the current bit of a
  two-valued source goes from 0 to 0.531 bits about the next bit when the
  chance of a repeat moves from 0.5 to 0.9.
- **Neutral.** A matched run in which success at prediction has no effect
  on what persists. It shows how much of a rise variation and exposure
  alone give.

Each verdict is recorded as **supported**, **contradicted**,
**unresolved** or **outside the model's scope**. A control that applies
and is missing, or precision too low to tell, leaves the second verdict
unresolved. A flat curve does not by itself say whether structures
changed.

## Three choices made here

Each could have gone another way. These are proposals for the owner.

| Choice | Taken here | The alternative |
| --- | --- | --- |
| Information about what? | The environment's future | Anything about the environment, present and past included (memory). Memory is reported beside the measure, not in place of it. |
| Summarised how? | The sustained level of the leading 1% as headline, the median beside it | The median alone. The owner's own account has the frontier rising while most structures stay simple. |
| How much rising? | One advance as the first milestone | Two or more in succession. That is progression and comes after the first. |

## Left out on purpose

Why the measure rises, what pays for it, whether the process creates its
own next opportunity, where information becomes concentrated, and where
it stops. Those are explanations, tested once a rise is in hand.

The independent review has proposed putting a candidate explanation on
this page as two further claims: that depletion raises the predictive
information the remaining supply *requires*, and that this is what drives
the rise in what structures *hold*. They are written out in
`FORMAL-STATEMENT.md`, section 4.6. **Whether they belong on this page is
for the owner.** He asked for the target to be the rising measure and
nothing else, so they are not here unless he says so.
