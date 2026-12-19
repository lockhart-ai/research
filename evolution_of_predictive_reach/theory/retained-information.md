# What does a structure retain?

**Scope.** Q0.1, Q1.3 and Q2.3. This design calculation bears on the cost
assumed in P05 and on the neutral comparison proposed for I010 (P24).
No population is simulated. The information identities follow from the
chain rule. The physical conclusions depend on the specified boundary.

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

This violates the proposed inequality with
$(\Delta S_W+Q_{\rm diss}/T)/(k_B\ln 2)=0$. No claim about the ratio
to zero heat is needed. The conditional data processing step in the
corollary is unaffected.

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

## Reproduce

From the project directory run `python3 theory/test_retained_information.py`.
The checks enumerate probabilities independently of the proposed reactor
and estimator. The [proposed I010 patch](../programme/proposals/I010-retained-information.patch) records
the scoring rule and calibration for review when that experiment resumes.
It leaves the current proposal and its registration status untouched.
