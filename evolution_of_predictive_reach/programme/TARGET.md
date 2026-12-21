# The target

**Draft for agreement. Not adopted.**

One page. It formalises only the root hypothesis: a rising informational
measure. Existing models are scored against it, and then we iterate. The
owner's words govern (`FUNDAMENTAL-QUESTION.md`):

> Under what conditions does the dissipation of free energy give rise to the progressive accumulation of predictive information within localized physical structures?

> The only thing I want to show is that in a driven kinetic thermodynamic system that supports encoding information about the environment in subsystems, there is a way to show that that environmental information quantity can increase naturally so if you play such a system forward you see rising quantities of encoded environmental information.

## The measure

For a structure $u$ present at time $t$:

$$I_u(t) \;=\; I\big[\,S_u(t)\,;\,E_u(t+\tau)\,\big] \quad\text{bits}$$

- $S_u(t)$ is the structure's state at time $t$, as it stands. Not its
  history, and not anything an observer remembers about it.
- $E_u(t+\tau)$ is what its environment does a fixed lead $\tau$ later.
- $I[\cdot\,;\cdot]$ is mutual information, taken over repeated runs of
  the same system.

In words: how many bits the structure's present state tells you about what
its environment does next. This is the predictive information of Still et
al. 2012.

Declared before any run: what counts as a structure, what $E$ is, and the
lead $\tau$.

## The summary over structures

- **Frontier** $M_{\text{front}}(t)$: the largest value held by at least 1%
  of the structures present, sustained throughout a window of fixed length
  ending at $t$.
- **Typical** $M_{\text{typ}}(t)$: the median over the structures present.

The frontier is the headline. The typical value is always reported beside
it.

## The hypothesis

Run a driven system forward from structures that hold no information.
Then there are times $t_1 < t_2$, both after the system's initial
settling, such that

$$M(t_2) - M(t_1) \;\ge\; \delta
\qquad\text{and}\qquad
\big[M(t_2) - M(t_1)\big] - \big[M^{0}(t_2) - M^{0}(t_1)\big] \;\ge\; \delta .$$

- $M$ is the summary above.
- $M^{0}$ is the same summary in a matched control in which what a
  structure holds has no effect on what happens to it.
- $\delta > 0$ is a margin fixed in advance.

In words: the measure rises and stays risen, by more than it does when the
information cannot matter.

The control is the one guard kept. Without it the target is met too
easily: a structure wired at random and pushed around by its environment
already holds a good part of what there is to know.

## Three choices made here

Each could have gone another way. These are proposals for the owner.

| Choice | Taken here | The alternative |
| --- | --- | --- |
| Information about what? | The environment's future | Anything about the environment, present and past included (memory). Memory is reported beside the measure, not in place of it. |
| Summarised how? | The frontier as headline, the typical value beside it | The typical value alone. The owner's own account has the frontier rising while most structures stay simple. |
| How much rising? | One sustained rise | Several successive rises, none arranged by hand. That is the stronger form and comes after the first. |

## Scoring a model against it

For any model, published or ours:

1. Say what its structures are, what $E$ is, and the lead.
2. Run it forward and compute $I_u(t)$ for the structures present.
3. Plot $M_{\text{front}}(t)$ and $M_{\text{typ}}(t)$, with the control.
4. Record one of four outcomes.

| Outcome | Meaning |
| --- | --- |
| Rises beyond the control | Meets the target |
| Rises, but no more than the control | The rise is what variation or exposure alone gives |
| Flat | Structures hold a fixed amount; nothing in the model changes them |
| Does not apply | The model has no structures that persist, or no environment to predict |

Most published models are expected to score flat, because their
structures are designed and do not change over a run. That is still a
result: it says what a model lacks before the measure can rise.

## Left out on purpose

Why the measure rises, what pays for it, whether the process creates its
own next opportunity, where information becomes concentrated, and where it
stops. Those are the explanations, and they are tested once a rise is in
hand. They stay in `FUNDAMENTAL-QUESTION.md`. `FORMAL-STATEMENT.md` is a
long reference for the terms and is not the target.
