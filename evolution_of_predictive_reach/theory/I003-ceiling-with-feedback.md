# The ceiling on prediction where a subsystem alters its environment

Bears on: Q5 (the bound that replaces K01), Q3.3 (K09's law with a ceiling
produced by the consumers), Q3.1 (whether depletion generates a sequence of
opportunities). Written for iteration I003 on 2026-12-18, after its
pre-registration (commit 8a9c94b). No principle ID yet; IDs are assigned at
assessment.

Each statement carries one of four words. **Proved**: follows from the stated
assumptions by the argument given. **Derived under assumption n**: a
calculation that needs the numbered assumption. **Argued**: a reason is given,
not a proof. **Conjectured**: stated without either. Each result names the
script in `iterations/I003-ceiling-with-feedback/checks/` that checks it.

Scope. Results 1 to 4 and 6 assume no heredity, reproduction or variation:
physics alone. Result 5 takes the manuscript's reinvestment law as given;
its free-entry remark assumes numbers that follow return (heredity assumed).

Wording (D015, KL07). Everything is at one temperature. The fuel is the feed.
The load is whatever a consumer maintains with what it takes up. Total uptake
never exceeds the feed (Result 6). "Return" to a forecast means effort cost
avoided, or substrate taken before it decays, out of a supply fixed from
outside. No net gain is claimed.

## 0. Setting and assumptions

Three quantities are kept apart throughout.

- **Available.** A = I(next stock; everything up to now): what exists to be
  known about the altered part's future.
- **Held.** q = I(consumer's state; next stock) for a consumer of stated
  memory.
- **Valued.** The change in what a consumer secures when its forecast is
  replaced by an independent copy with the same variance, activity and cost.

Assumptions, numbered. Result 1 uses none of them.

1. **One well-mixed stock in discrete steps.** Stock before harvest u_t,
   residual after harvest x_t, next stock u_{t+1} = r x_t + f_{t+1}, with
   retention 0 <= r < 1. Symbols are deviations from means. The residual is
   the record of use: a harvest lowers it and the mark decays as r^h, so the
   record's lifetime is -1/ln r. It is public because it is the stock.
2. **An exogenous feed.** f_{t+1} = a f_t + eps_{t+1}, eps Gaussian white
   noise of variance sigma^2, independent of everything earlier. Nothing acts
   on the feed. Write p_t = r x_{t-1} + a f_{t-1}, so u_t = p_t + eps_t.
3. **Harvest linear in a forecast.** x_t = u_t - g uhat_t with g >= 0, the
   strength of the feedback (the consumers' aggregate activity). This is the
   first-order response of mass-action uptake to a modulated effort
   (section 4), valid for fluctuations small against the mean stock.
4. **Commitment one step ahead.** uhat_t = E[u_t | what the consumer held at
   t - 1].
5. **Classes of consumer by what is held.** (F) the full state, so
   uhat_t = p_t. (R_k) the last k values of the public record, the feed
   itself hidden. (P) a private noisy signal s_t = p_t + nu_t.
6. **Mass-action uptake over a harvest window, effort fixed within it.**
   During the window the stock falls as dU/ds = -E U with E the total effort.
7. **A convex cost of effort**, (k/2) times the squared modulation.
8. **The manuscript's reinvestment law** (its Assumptions 2, 4 and 5; K09):
   dq/dt = (eta alpha / l) q (1 - q/Q) - lambda q.
9. **Activity proportional to the trait.** g = chi q for one consumer class,
   g = N chi q for N identical readers of one stock.
10. **Numbers follow return** (heredity). Used only in the free-entry remark
    of section 5.
11. **A feed that is not anticorrelated**, a >= 0.

Why this setting is enough. The feed has adjustable predictability (a), the
record adjustable lifetime (r), the feedback adjustable strength (g). A
Gaussian variable has no entropy cap, so a saturation found here is not the
finite-alphabet cap of alert C7. Every mutual information is a closed form of
variances.

## 1. Result 1: the bound that replaces K01

**Statement (proved; no assumption beyond the existence of a joint
distribution; physics alone).** Let S_t be a consumer's state, E_t the state
of everything else, and Y_{t+1} any part of the environment one step later.
Write m = I(S_t; E_t) (memory), P = I(E_t; Y_{t+1}) (the environment's own
one-step predictability, with the consumer acting), and

    T = I(S_t; Y_{t+1} | E_t)

(the information the consumer's state carries about the next value that the
present environment does not: a one-step transfer entropy from consumer to
environment). Then

    I(S_t; Y_{t+1})  <=  min{m, P} + T,                               (1.1)
    T  <=  H(S_t | E_t)   for a discrete state,                        (1.2)
    T  <=  I(A_t; Y_{t+1} | E_t)   if S_t acts on Y only through an action A_t.   (1.3)

Proof. I(S; Y) <= I(S; E, Y) = I(S; E) + I(S; Y | E), and
I(S; Y) <= I(S, E; Y) = I(E; Y) + I(S; Y | E). (1.2) and (1.3) are the usual
bounds on a conditional mutual information and data processing.

**Reduction to K01.** T = 0 exactly when S_t and Y_{t+1} are independent
given E_t, which is the manuscript's Assumption 1. Then (1.1) is K01. For the
feed, T = 0 whatever the consumers do, so K01 holds for the feed: this is
I001's item 6 and is not new.

**What is new in it.** K01's two ceilings each rise by the same single term,
and nothing else. P is the predictability of the environment *with the
consumer running*: it depends on activity (Result 2). T is positive only if
the consumer has state the environment's present does not determine (1.2): a
consumer whose state is a function of the public record has T = 0 and obeys
K01 in its closed-loop form.

**T is not a quantity of value (derived under assumptions 3, 6, 7).** A
consumer that adds a private random component to its harvest raises T,
leaves the covariance of its effort with the stock unchanged and pays for the
extra effort. Held information about the altered substrate rises and what is
secured falls. In the worst case the consumer writes a private coin into the
substrate: q = T = ln 3 for a three-sided coin, with m = P = 0.

**Closed form in the linear Gaussian model (derived under 1 to 5(P)).** With
harvest g phi s_t, phi = Var(p)/(Var(p) + sigma_nu^2):

    T = (1/2) ln(1 + g^2 phi^2 sigma_nu^2 / sigma^2).

Check: `check_T1_bound.py`. 4,000 random finite Markov chains with feedback:
(1.1) and (1.2) never violated; K01's form violated in 2,797, by up to 0.427
nats. 4,000 without feedback: K01 never violated, T = 0. Linear Gaussian
model, 108 parameter sets: (1.1) holds, the formula for T matches a direct
determinant calculation, K01's form is exceeded in 17.

## 2. Result 2: the information available, as a function of activity

**Statement (derived under assumptions 1 to 4 and 5(F)).** Let c = r(1 - g)
and sigma_f^2 = sigma^2/(1 - a^2). The predictable part of the stock obeys
p_{t+1} = c p_t + r eps_t + a f_t, and

    V_p(g) = Var(p) = [ r^2 sigma^2 + a^2 sigma_f^2 + 2 r a sigma^2
                        + 2 c a^2 (r sigma^2 + a sigma_f^2)/(1 - a c) ] / (1 - c^2),   (2.1)
    A(g) = I(u_{t+1}; everything up to t) = (1/2) ln(1 + V_p(g)/sigma^2).              (2.2)

Derivation. Var(p)(1 - c^2) = Var(w) + 2c Cov(p_t, w_t) with
w_t = r eps_t + a f_t; Cov(p_t, w_t) = a^2 Cov(p_t, f_{t-1}); and
Cov(p_t, f_{t-1}) = (r sigma^2 + a sigma_f^2)/(1 - a c) from its own
recursion. The only fresh noise in u_{t+1} is eps_{t+1}, which gives (2.2).
For class (F) the consumer's state is a function of the environment's
present, so T = 0 and A(g) is also the P of Result 1.

Properties.

- (i) **g = 0** gives the undisturbed stock,
  Var(u) = sigma_f^2 (1 + a r)/((1 - a r)(1 - r^2)): K01's ceiling. A(0)
  grows without bound as the record's lifetime grows (r -> 1).
- (ii) **g = 1** gives V_p = sigma^2 [(r + a)^2 + a^4/(1 - a^2)]. This stays
  finite as r -> 1: once the predictable part is taken, the record's lifetime
  enters only through one step of carry-over.
- (iii) **A falls as g rises from 0 to 1 (proved under 11).** For
  0 <= c <= r every term of (2.1) increases with c.
- (iv) **A(g) <= A(0) for 0 <= g <= 2 (proved under 11).** For c < 0 the
  bracket in (2.1) is smaller than at |c| and the denominator is even in c,
  so V_p(c) <= V_p(|c|) <= V_p(r).
- (v) **Above g = 1 the harvest overshoots**, c is negative, and the residual
  carries the forecast with its sign reversed. A rises again and diverges at
  g_c = 1 + 1/r, where the linear loop is unstable (a period-two boom and
  bust). This is the only route found by which activity raises what there is
  to know.

So within this setting consumers that exploit a forecast shorten the
correlation time of what they exploit (|c| < r for 0 < g < 2). The sign of
the feedback follows from mass balance and is not chosen.

Check: `check_T2_available.py`. (2.1) against a Lyapunov solve, 2,000 random
parameter sets: relative error 3e-15. (i), (ii): errors below 1e-14. (iii),
(iv): 625 pairs (a, r) on fine grids of g, no exception. Examples (nats), a =
0.5, r = 0.9: A = 1.459, 0.709, 0.556, 0.582, 1.109 at g = 0, 0.5, 1, 1.5, 2.
With r = 0.9999: A(0) = 4.95, A(1) = 0.602.

## 3. Result 3: what a competent exploiter leaves (constraint 4)

**3a. The residual is uncorrelated with what its maker held, exactly at
g = 1 (proved under 3, 4; any class of consumer).**
Cov(x_t, uhat_t) = (1 - g) Var(uhat_t), because u_t - uhat_t is orthogonal to
everything the forecast was built from. At g = 1 the residual is uncorrelated
with every variable the consumer held; with Gaussian noise, independent of
it. For g < 1 part of the pattern is left; for g > 1 it is left with its sign
reversed. "Competent" therefore has to mean g = 1, and section 4 says when
consumers arrive there.

**3b. An exploiter holding k symbols of the record leaves structure at lag
k + 1 and nowhere nearer (proved under 1 to 4, 5(R_k), g = 1).** In the unique
stationary linear equilibrium the consumer's weights on x_{t-1}, ..., x_{t-k}
are (r + a, a^2, ..., a^k) and the residual obeys

    x_t = a^(k+1) x_{t-k-1} + eps_t.                                   (3.1)

Proof. With weights b_j on the record net of the carry-over,
(1 - aL)(1 + b_1 L + ... + b_k L^k) x = eps, an autoregression of order
k + 1. Orthogonality (3a) makes the autocorrelations at lags 1 to k vanish,
and the Yule-Walker equations then force the coefficients at lags 1 to k to
vanish. The product must equal 1 - phi L^(k+1), which requires phi = a^(k+1)
and b_j = a^j. Conversely those weights are the regression of u_t on the k
symbols when x obeys (3.1).

Consequences.

- The rule the archive's relay assigned by hand ("a type of record length k
  writes the lag k + 1"; K22, X11) is here produced by depletion. It needs a
  hidden feed with memory (a > 0). With a = 0, or with the feed observed, one
  symbol of the record is sufficient and nothing is left: the residual is
  eps_t, which no causal capability can predict. That is P12's sufficiency
  of the record's balance, derived.
- What is left for a greater memory is, in information,
  -(1/2) ln(1 - a^(2k+2)) nats, and in predictable variance
  sigma^2 a^(2k+2)/(1 - a^(2k+2)). Both fall geometrically in k. The gain to
  one reader of k + 1 symbols entering a community of k-symbol readers is
  a^(2k+2) Var(x_k) > 0.
- A lower-memory exploiter acting first leaves the higher-order structure
  intact for a later one: with nested records the later consumer takes
  a^(k+1) x_{t-k-1} and the final residual is that of the deeper memory
  alone.

**3c. The total over the whole sequence is bounded by what the untouched
stock offered (proved under 1 to 4, 5(R_k), 11).** For every k,
Var(uhat) <= V_p(0), since Var(u) = (r^2 + 2ra) Var(x_k) + sigma_f^2
<= sigma_f^2 (1 + r^2 + 2ra) <= Var(u) at g = 0. With no carry-over (r = 0,
a supply that passes once) the stages telescope to the feed's own predictable
variance a^2 sigma_f^2.

One thing the sketch did not anticipate. With carry-over, the forecast
variance of a community is *larger* for shorter memory: at a = r = 0.9 it is
9.42, 8.32, 7.77 sigma^2 for k = 1, 2, 3 and 6.69 for full information. An
incomplete exploiter leaves variance that is carried over and met again. An
individual gains by lengthening its record; a community in which all have
done so meets a less predictable stock. This is K22's frozen-history finding
and P09, derived.

**Answer to constraint 4.** True, with conditions: at g = 1 in a linear
setting the residual is unpredictable to the capability that produced it
(3a). Structure survives for a greater memory only if the feed has hidden
state; it sits at the next lag, carries a geometrically shrinking amount, and
the whole sequence carries no more than the untouched stock did (3b, 3c).
Outside the linear Gaussian setting "uncorrelated" is weaker than
"independent", and a nonlinear reader counts as a greater capability; this is
not analysed.

Check: `check_T3_whitening.py`. (3.1), the weights and Var(x) to 1e-15 for
twelve (a, r, k); the weights are the fixed point of the consumers' own
regression and are reached by damped iteration from zero (undamped iteration
is unstable when a^2 > 1/2 for k = 1: the map's slope at the fixed point is
-a^2/(1 - a^2)); a simulated series of 399,000 steps at a = 0.8, k = 2 has
autocorrelations -0.0004, +0.0011, +0.5115 at lags 1, 2, 3 (a^3 = 0.512;
standard error 0.0016).

### The same question for information ratchets (pointer from the coordinating session)

Read for this: the repository's note
`literature/notes/boyd2017-requisite-variety.md` (the PDF is not in this
worktree), and one retrieval of the preprint's first third through a tool's
summary (ar5iv rendering of arXiv:1609.05353). Not read in full.

What the source supports, at that level of reading: work per symbol is at
most kT ln 2 times the rise in entropy rate from input to output tape; a
memoryless ratchet cannot use temporal correlations; finite ratchets do not
reach the bound; a sequence of ratchets, each fed the last one's output, is
proposed as a way to approach it, with the analysis deferred.

What follows from that (derived by me from the bound, not stated in what I
read). For any chain of ratchets on one tape the works telescope:
sum of W_i <= kT ln 2 (h_final - h_input) <= kT ln 2 (log2 |alphabet| -
h_input). The total is bounded by the tape's redundancy however many stages
there are. Fuel and load there: the heat bath supplies the energy, the tape's
redundancy is the free energy spent, a work store receives it. This is K31's
"correlation as fuel", and D015's first reading (free energy passed from a
driving reservoir to a driven one). In the stock model the forecast is K31's
other case, a cue that points to fuel.

Where the pointer does not hold as given. The tool's account says a
memoryless ratchet, being a memoryless channel, tends to *reduce* the tape's
correlations. So a low-memory stage does not leave the higher-order structure
intact for the next; it degrades it without being paid for it. That differs
from 3b, where the lower-memory exploiter is a deterministic, invertible
linear filter and leaves the next lag untouched. Whether a ratchet chain's
later stages see intact or degraded structure for a given design is not
established by what I read.

What would have to differ for the sequence not to end: a stage whose output
has a lower entropy rate than its input. By the same bound that costs at
least kT ln 2 per bit of structure created, so creation followed by
exploitation returns no more than it cost; or structure has to be resupplied
from outside, which is the feed. In the stock model the corresponding object
is the overshoot branch of Result 2(v), and Result 4 gives its price.

## 4. Result 4: what is valued

**Statement (derived under assumptions 3, 6, 7; first order in the
fluctuations).** Let Ebar be the mean total effort over a window,
phi(E) = (1 - e^(-E))/E, and

    theta(Ebar) = -phi'(Ebar)/phi(Ebar) = 1/Ebar - 1/(e^Ebar - 1),      (4.1)

which is 1/2 as Ebar -> 0 and falls toward 0 as Ebar grows. Then

    residual:  x = e^(-Ebar) (u - g uhat),     r = r0 e^(-Ebar),       (4.2)
    valued part of a consumer's uptake, per unit of its own modulation:
        Var(uhat) phi(Ebar) (1 - theta g),                              (4.3)

and with the cost of assumption 7 the best a consumer holding q nats about
the stock can secure is

    w(q, g) = phi^2 (1 - theta g)^2 Var_g(u) (1 - e^(-2q)) / (2k)   for theta g < 1,   (4.4)

zero otherwise. Var_g(u) = sigma^2 + V_p(g).

Derivation. A consumer's uptake is (its effort) x U x phi(E). The terms of
second order that involve its own modulation are its covariance with the
stock, times phi, and its covariance with the others' total modulation, times
the mean stock and phi'. The second is the stock it does not meet because the
others, acting on the same forecast, are removing it during the window.
Replacing the consumer's forecast by an independent copy of equal variance
removes exactly (4.3) and nothing else: that is the matched removal.

What it says.

- theta is derived from the kinetics, not chosen. It is the fraction of the
  aggregate removal of the pattern that a consumer's own harvest experiences.
  Sequential access (each consumer meets what its predecessors left) would
  give theta = 1 at the margin. An instantaneous split of the stock, in which
  nobody's uptake reduces what another meets within the step, would give
  theta = 0; mass action does not allow it.
- **The three quantities separate.** At g = 1/theta the valued part is zero
  while the information available (Result 2) and held are positive. Under
  mass action 1/theta >= 2, so consumers who each gain from one more unit of
  modulation continue past g = 1: the stock averaged over the window loses
  its pattern while the residual at the window's end carries it reversed.
  With sequential access they stop at g = 1 and the residual is clean (3a).
- **Activity stops short of the instability.** 1/theta(Ebar) <
  1 + 1/(r0 e^(-Ebar)) for every Ebar > 0 and r0 <= 1 (checked on a grid; the
  margin is 2 Ebar/3 at small Ebar with r0 = 1). The overshoot branch of
  Result 2(v) is entered but its divergence is not reached.
- The return coefficient (1 - theta g)^2 Var_g(u) never exceeds its
  undisturbed value on 0 <= g <= 1/theta (175 parameter sets, no exception).

Check: `check_T4_value.py`. Exact nonlinear uptake by Gauss-Hermite
quadrature against (4.2) and (4.3) for Ebar = 0.02 to 3 and g from 0 to 2.5:
agreement to better than 2e-3 at fluctuations of 0.2% and of 2% of the mean. `check_T5b_range.py` for the last two bullets.

## 5. Result 5: K09's law when the consumers produce its ceiling

Take the manuscript's law (assumption 8) and replace its two constants by the
functions derived above, with activity tied to the trait by assumption 9:

    dq/dt = lambda q [ R(g) (1 - q/Q(g)) - 1 ],   g = chi q,           (5.1)
    Q(g) = A(g)   (Result 2),
    R(g) = R0 (1 - theta g)_+^2 Var_g(u)/Var_0(u)   (Result 4),  R0 = eta alpha0/(l lambda).

The record's finite lifetime enters through r, in A(g), in Var_g(u) and in
g_c. chi = 0 is K09 exactly. Fixed points satisfy q* = Q(g*)(1 - 1/R(g*)),
g* = chi q*, which is K09's expression evaluated at the consumers' own
activity.

**5a. Classification (derived under 1 to 9).**

- **Threshold.** Unchanged: a positive fixed point exists exactly when
  R0 > 1, because activity vanishes with the trait. K15's caveat carries
  over: this is a seeded deterministic limit.
- **With crowding at or above its mass-action value** (theta > r/(1 + r),
  which mass action always satisfies): every fixed point has g* < 1/theta <
  g_c, so the trait is bounded by the largest Q on that range, which is
  finite. For g* <= 2 it is below K09's value with undisturbed parameters,
  q* <= Q(0)(1 - 1/R0), by Result 2(iv) and R(g) <= R0. The loop has a finite
  fixed point; there is no growth.
- **With crowding switched off** (theta < r/(1 + r); theta = 0 is the
  instantaneous split, which is hypothetical): R(g) and Q(g) both diverge at
  g_c. The K09 fixed point survives only as a locally stable state; above an
  unstable point the trait, the ceiling and the return coefficient rise
  together and reach the edge of the linear model in finite time. What
  happens then is Result 6.

**The assumption responsible for saturation** is therefore assumption 6 in
the form theta > r/(1 + r): a consumer's harvest is taken from a stock that
the others exploiting the same forecast are depleting at the same time. It
acts through the factor (1 - theta g), which sends the valued part to zero
before activity can reach the point where the consumers' own imprint
dominates. Assumption 11 and the fixed supply are not what stops the loop in
the linear model; the fixed supply is what stops it when assumption 6 is
removed (Result 6).

**5b. Public record (derived under 1 to 9; physics alone for fixed N).** With
N identical readers of one stock, g = N chi q. As N grows the fixed point
moves to R(g*) = 1, K09's threshold, with total activity fixed at the root
g-dagger of R(g) = 1 and each reader's trait falling as 1/N. The readers
themselves lower the return coefficient to l lambda/eta. With numbers that
follow return (assumption 10) the same end point is approached by entry. If
crowding is switched off the public record does not stop the runaway: every
reader's activity adds to the common imprint.

**5c. K10's optimum (computed, not derived in closed form).** With the
consumer-produced ceiling and a private stock, the best reinvested fraction
at return number 4 moves from K10's 0.500 to 0.485, and the net return at the
optimum falls from 0.365 to 0.042, 0.012 and 0.002 (units of alpha0) for
chi = 0.5, 2 and 10.

**5d. Fixed-supply control in the law (K14).** With the return to the lineage
held at a matched external constant, net return is greatest at zero
reinvestment for every chi, as K14 found. The interior optimum of 5c is
evidence that the trait raises the lineage's share, not that it raises the
supply.

Limits of 5. The law is assumed, not derived, and so is assumption 9 (the
exact relation between activity and information held is monotone and
saturating, not linear). Uniqueness of the fixed point is not general: it
held in 400 random parameter sets with R0 up to about 3,000, and fails at
R0 = 10^6, chi = 2, where a second stable point sits just below g = 1/theta.
Over the sliver 2 < g < 1/theta, which exists only when the mean effort is
not small, A(g) exceeds A(0) in 40 of 175 parameter sets scanned, by at most
0.20 nats, with the return coefficient near zero there. The pre-registered
expectation that A(g) <= A(0) over the whole reachable range is false in that
sliver.

Check: `check_T5_law.py`, `check_T5b_range.py`.

## 6. Result 6: the fixed supply

**Statement (proved for the nonlinear model; physics alone).** Let the stock
obey U_{t+1} = r0 (1 - h_t) U_t + F_{t+1} with harvested fraction
0 <= h_t <= 1 and mean feed phi_F. In a stationary state the mean uptake is

    W = phi_F h_w / (1 - r0 (1 - h_w)),   h_w = E[h U]/E[U] = E[h] + Cov(h, U)/E[U],   (6.1)

so W <= phi_F, with equality only if nothing is left to decay. A forecast
changes total uptake only through Cov(h, U): harvesting more when there is
more. That part is substrate taken before it decayed (loss avoided); the rest
of any change is a change in mean effort, which needs no information.

Proof. Take the mean of the recursion: E[U] = r0 (E[U] - W) + phi_F and
W = h_w E[U].

**Simulation of the branch that grows** (`sim_K14_nonlinear.py`; stock and
efforts clipped to their physical ranges; r0 = 0.95, mean effort 0.2, a =
0.5, feed fluctuation 5%; two seeds of 120,000 steps each). With the
instantaneous split (theta = 0) and g = 3, above g_c = 2.29: the
Gaussian-equivalent information about the next stock is 2.61 nats against
1.01 with no modulation; a consumer's return per unit of modulation is 28
times its undisturbed value; total uptake is 0.909 of the feed against 0.816,
of which 0.017 is the covariance term of (6.1) and the rest is a higher mean
harvested fraction, which a constant harvest obtains with no forecast. With
mass action the same g gives negative return per unit of modulation. Uptake
never exceeded the feed in any run.

So where the linear loop has no fixed point, information and the private
return to modulation rise together, and what the consumers jointly secure
because of forecasts is about two per cent of a supply that was there all
along (0.017 of the feed at g = 3, 0.023 at g = 6). A rising ceiling is not a
rising return.

## 7. Relation to Lee, Flack and Krakauer 2024 (KL03)

Does not reduce to it and does not contradict it; it supplies a sign their
model chooses.

- In their model the organism's effect on the environment's persistence is a
  rule with a sign parameter. Here the effect is derived from mass balance:
  consumers that gain from a forecast shorten the correlation time of what
  they exploit (|r(1 - g)| < r for 0 < g < 2). The stabilising sign would
  need g < 0, harvesting less when more is expected, which has negative
  return under (4.3). Their ratchet toward longer memory under private
  returns has no counterpart here.
- Private against public gives the same end state for the public case (no
  surplus) for the opposite reason. In theirs, free riders enjoy a benefit
  they did not pay for and memory unwinds. Here the shared effect is a cost,
  and many readers push the loop to K09's threshold (5b).
- Their square-root law for memory duration is not reproduced or tested. In
  3b the information left for one more symbol falls as a^(2k+2), so the
  memory worth holding at a given price per symbol grows as the feed's
  correlation time times a logarithm. The settings differ (their environment
  switches and the sensor is noisy; here the record is read exactly).
- Like theirs, this model contains no growth of reach: one scalar stock.

## 8. Where the derivation stops

1. **Space.** Everything is well mixed. The brief's spatial version was not
   attempted. The well-mixed result says what to look for: in space, crowding
   is local, so theta is set by how many consumers share one transport
   length, and a transported record need not be a single balance. Whether
   that breaks the sufficiency behind 3b's "one symbol is enough when the
   feed is observed" is gap 5 and is untouched.
2. **Result 5 rests on an assumed law and on assumption 9.** A derivation of
   the trait's dynamics from the stock model was not done.
3. **Beyond the linear regime** there is one simulation, not an analysis. The
   amplitude and information content of the boom-and-bust state are not
   derived.
4. **Non-Gaussian structure** left after a linear exploiter (3a) is not
   analysed.
5. **A bound on held information in terms of memory alone**, beyond (1.1),
   was not found: (1.1) is tight (the private coin), so any sharper bound
   needs an assumption on what the consumer's private state can be.
6. **The ratchet setting** was read only through the repository's note and a
   tool's summary of part of the preprint.
