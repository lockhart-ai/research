# What does a structure retain?

**Scope.** Q0.1, Q1.3 and Q2.3. This design calculation bears on the cost
assumed in P05 and on the neutral comparison proposed for I010 (P24).
The joint measurement belongs to section 4. No population is simulated.
The identities follow from the chain rule. The physical conclusions
depend on the specified boundary.

## One forecast, three physical readings

At age $t$ sample a structure $S_t$ and a specified trace $R_t$ in its
surroundings, both present **before** the event $Y_{t+\tau}$. Keep the
lead $\tau$, forecast task, sampling rule and resolution fixed. Age indexes
the comparison. Estimate each score across histories at that age, without
giving the predictor the history or pooling ages. Write $S,R,Y$ for one
such comparison. The chain rule gives

$$
J = I(S,R;Y)
  = I(S;Y) + I(R;Y\mid S)
  = I(R;Y) + I(S;Y\mid R).
$$

These are two ways to account for the same total. Subtract the earlier
identity from the later one to follow changes. For example, a rise in $J$
at fixed $I(S;Y)$ is exactly a rise in what the trace adds given the
structure. Both conditional terms can count the same bit. Adding them
would count it twice. Neither term measures a direction of transfer.
Separating unique, shared and joint contributions further would require
additional definitions such as those in [Williams and Beer (2010)](https://arxiv.org/abs/1004.2515)
(not read in full).

Compute differences on matched observations for the same unit **before**
taking medians or frontiers. The structure with the largest internal score
may belong to a different pair from the one with the largest joint score.
Compare the same physical regions even if the medium becomes more densely
marked. Keep a trace shared by several readers as a single physical record
when scoring the group.

### Checks with a known answer

Let a fair cue specify which of two sites will receive the next delivery.
All records are formed before the delivery. Here are three arrangements
for that same task, with scores in bits.

| Arrangement | Structure | Trace | Pair |
| --- | ---: | ---: | ---: |
| Trace alone preserves the cue | 0 | 1 | 1 |
| Structure and trace both preserve the cue | 1 | 1 | 1 |
| Structure alone preserves the cue | 1 | 0 | 1 |

Passing from the first arrangement to either of the others raises the
internal score. In both cases exactly one bit is predictable from the
pair throughout. The scores alone cannot tell who copied whom.

Now let $S$ be an independent fair orientation, left or right. The trace
reports whether the cued site matches that orientation, with independent
error probability $p$. A reader with the orientation and the trace can
recover the site up to the reporting error. Either alone leaves it fair.
Even the joint distribution of the two physical states is uniform for
every $p$. Only their relation **to the target** changes.

| Error $p$ | Structure | Trace | Pair, $1-h_2(p)$ |
| ---: | ---: | ---: | ---: |
| 0.50 | 0 | 0 | 0 |
| 0.25 | 0 | 0 | 0.188722 |
| 0 | 0 | 0 | 1 |

Here $h_2$ is binary entropy in bits. These rows are calibration cases.
Changing the error by hand supplies the gain. What physical processes
could improve the match spontaneously?

### What would establish a rise?

Choose the unit, time windows, primary score, minimum detectable change
and persistence requirement before measuring. Compare early and late
records on the same future task as well as in their native environments.
Use the same controls as for an internal record, including ordinary
relaxation, a fixed reader and a matched neutral process (leaf 6.3).
Check the larger joint estimator on known laws at the actual sample size.
Report uncertainty for paired changes, including dependence between
readers sharing a trace. To claim a gain confined to the pair, resolve a
joint increase and bound each individual change within its stated margin.
Failure to detect an individual change is insufficient.

A trail that controls the next delivery could predict its own effects.
Separate an exogenous forecast from a forecast of a future the reader or
trace helps create. Establishing use also requires a physical way for the
reader to combine the clues before the deadline. Compare intact and
disrupted access to each record and to both, against matched shams. A
statistical shuffle alone cannot establish what the reader actually uses.

For the comparison of early and late records in leaf 2.3, cross reader
age with trace age on matched challenges. Let $J_{ab}$ be the pair score
for reader cohort $a$ and trace cohort $b$, each early (0) or late (1).
The contrast $(J_{11}-J_{10})-(J_{01}-J_{00})$ asks whether switching to
the later trace adds more predictive information alongside the later
reader’s state. The net change of intact pairs is $J_{11}-J_{00}$. For
example, if intact pairs each predict one bit and exchanged pairs predict
nothing, the match matters but there has been no increase over time.
Repeat the comparison for capture and persistence to test actual use.
Check that exchanging traces leaves the task, access time and available
fuel unchanged. If exchanges are physically impossible, leave this
comparison open.

## Two readings and one record

Let $W$ and $W'$ be the physical state before and after an episode. Let
$Z$ be **the same target** in the joint distribution of both readings.
Expand $I(W,W';Z)$ in the two possible orders and subtract.

$$
I(W';Z)-I(W;Z) = I(W';Z\mid W)-I(W;Z\mid W').
$$

The first term on the right is what a second reading adds for an observer
who kept the first. The second term is what the observer would lose by
discarding the first. Both can be positive when the left side is zero.
Do not telescope these terms across different future targets. For a
moving forecast, compare early and late structures on the same task at
the same lead.

## A finite check of the proposed heat bound

[The preprint](../literature/notes/takahashi2026-physical-intelligence.md)
uses $I(W';X\mid W)$ on the left of Lemma 1 and the marginal entropy
change of the learner on the right. Take $X=Z$, a fair external bit
drawn once per episode and held fixed throughout it. The entire signal
history then carries exactly that bit.

**Assumptions.** The learner is a fair bit independent of $Z$. Its two
states have equal energy. Given $Z=z$, both jump rates are $r_z$ during a
fixed time $\tau$. Only the learner jumps. This is a bipartite Markov
process with a static external coordinate. Each forward to reverse rate
ratio is one. The uniform distribution satisfies detailed balance. The
signal changes the kinetics without changing the equilibrium weights.
There is no work protocol, reset or reference register inside the learner.

**Calculation.** The probability of ending in the opposite state solves
$\dot p_z=r_z(1-2p_z)$ with $p_z(0)=0$. Thus

$$
p_z(\tau) = \frac{1-e^{-2r_z\tau}}{2}.
$$

Choose $r_0\tau=-\ln(0.8)/2$ and $r_1\tau=-\ln(0.2)/2$. The probabilities
of different endpoints are 0.1 and 0.4. Conditional on either signal,
both endpoint distributions are uniform. Therefore $I(W;Z)=I(W';Z)=0$,
$\Delta S_W=0$ and $Q_{\rm diss}=0$ since every jump exchanges zero heat.
Given the first reading, the second reveals whether the endpoints differ.
Writing $h_2$ for the binary entropy in bits gives

$$
I(W';Z\mid W)
=h_2(0.25)-\tfrac12[h_2(0.1)+h_2(0.4)]
=0.09130503\ldots > 0.
$$

This violates Lemma 1 under the stated marginal entropy convention.
Since $X=Z$, the two sides of the conditional data processing inequality
are equal. The same example therefore violates the proposed benchmark
$I(W';Z\mid W)\leq Q_{\rm diss}/(k_BT\ln 2)$ at zero marginal entropy
change. No ratio with a zero denominator is needed.

[Corollary 1 in v2, Eqs. 13–16](https://arxiv.org/html/2602.05463v2)
explicitly assumes the lemma’s inequality. Its conditional implication
remains valid. What fails is the inference that the physical conditions
listed in the lemma suffice to apply that benchmark. For this static
target the net change $I(W';Z)-I(W;Z)$ is zero. The extra 0.091305 bits
are precisely $I(W;Z\mid W')$ in the identity above.

**Does a frozen signal matter?** If $X$ denotes the full input stream,
let the signal itself flip at a positive, state-independent rate. The four
joint states now communicate and still obey detailed balance at the uniform
law. On a finite interval both constant input paths have positive
probability. They still give distinct flip probabilities for the learner.
The two readings therefore carry positive information about the path,
while either endpoint alone is uniform given any path.

**Boundary check.** If a physical reference $R$ initially equals $W$
and remains fixed, the initial joint entropy is one bit. At the end it
is $1+h_2(0.25)$ bits. The enlarged system has consumed a correlation.
The same zero entropy change cannot be used for that boundary. The
calculation establishes no universal price for keeping a record.

[Barato, Hartich and Seifert (2013), §V](https://arxiv.org/pdf/1212.3186#page=5)
describe this kinetic mechanism for trajectory information rates. Here
we evaluate a finite pair of readings. [Goldt and Seifert (2017), supplement
S29–S30](https://arxiv.org/pdf/1611.09428#page=8) integrate learning rates
with static labels into a sum of changes in information held by individual
weights. The example leaves that result intact.

## What can be lost by grouping structures by their actions?

Let $S$ denote the declared internal state before arrival, $L$ the last
fuel form, $Y$ the next and $B=f(S)$ a deterministic grouping by behaviour.
Since $B$ is determined by $S$,

$$
I(S;Y)-I(B;Y)=I(S;Y\mid B),\qquad
I(S;Y\mid L)-I(B;Y\mid L)=I(S;Y\mid B,L).
$$

A bijection preserves both scores. Identical preparations on every
possible continuation do not suffice. Consider two readers under the
[I010 hidden source](https://github.com/lockhart-ai/research/blob/9ab45d664279cf832bca4c42816ae6e9ddcd773e/evolution_of_predictive_reach/iterations/I010-rising-curve/prereg.md#observation).
For each incoming form $x$, reader 1 replaces its state with $x$ and
reader 2 changes $(a,b)$ to $(b,x)$. Both prepare for the most recent
form. After two inputs their preparations match on every continuation.

| State before arrival | Prepared fraction | $I(S;Y)$ in bits | $I(S;Y\mid L)$ in bits |
| --- | ---: | ---: | ---: |
| Last form | 0.62 | 0.04195798 | 0 |
| Last two forms | 0.62 | 0.06604555 | 0.02408757 |

For a direct check, sum over all eight triples of hidden regimes with
switch probability 0.02 and independent emission error 0.25. The
probabilities of the fuel triples 000, 001, 010 and 011 are 0.2138,
0.0962, 0.0938 and 0.0962. Complementary triples have equal probabilities.
These give the table by ordinary conditional entropy. Both readers
retain $L$, so here the difference in held scores equals the difference
in conditional scores. The two differences need not agree in general.

Grouping the second reader by preparation erases 0.02408757 bits, more
than either A1 tolerance. The two readers have different copy prices.
This checks measurement only. It predicts no advantage in copying and
establishes no causal use of the older form.

## Does the preparation pay?

When $B$ is the prepared form, $I(B;Y)$ measures information expressed in
the current preparation. The residual $I(S;Y\mid B)$ is absent from that
preparation. It can still affect a later one. Two states of a counter may
prepare for the same form now but react differently to the next input.

For an exact check, use the four-state counter of I010. Step up on 1 and
down on 0, stopping at the ends. Under the same hidden source as above,
the stationary weights of (counter, regime) before emission are
$(1039,79),(373,157),(157,373),(79,1039)$ divided by 3296, with regime
0 first. Emitting the form, updating the counter and switching the regime
reproduces these weights. Compare two choices of preparation on that
identical state process.

| Prepared forms in state order | Held (bits) | In preparation (bits) | Residual (bits) | Match probability |
| --- | ---: | ---: | ---: | ---: |
| 0, 0, 1, 1 | 0.102904 | 0.093885 | 0.009019 | 0.678398 |
| 1, 1, 0, 0 | 0.102904 | 0.093885 | 0.009019 | 0.321602 |

Reversing both preparation labels is a bijection, so the information is
unchanged. With binary fuel it exchanges successes and failures. Both
readers exceed the proposed A1 held-information threshold of 0.0926 bits.
Only the first beats the constant preparation’s match probability of 0.5.
For a claim about return, check realised capture, copy cost, charge losses
and births. The stationary comparison alone cannot establish persistence.

## Reproduce

From the project directory run `python3 theory/test_retained_information.py`.
The checks enumerate probabilities independently of the proposed reactor
and estimator. The [proposed I010 patch](../programme/proposals/I010-retained-information.patch) records
the scoring rule and calibration for review when that experiment resumes.
It leaves the current proposal and its registration status untouched.
