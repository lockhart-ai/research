# The ceiling on prediction where a subsystem alters its environment

Bears on: Q5 (the bound that replaces K01), Q3.3 (K09's law with a ceiling
produced by the consumers), Q3.1 (whether depletion generates a sequence of
opportunities). Written for iteration I003 on 2026-12-18, after its
pre-registration (commit 8a9c94b). Revised the same day after the independent
review (`iterations/I003-ceiling-with-feedback/review.md`); numbers marked
R1 to R4 come from the reviewer's scripts in `review/`, everything else from
`checks/`. No principle ID yet; IDs are assigned at assessment.

Each statement carries one of four words. **Proved**: follows from the stated
assumptions by the argument given. **Derived under assumption n**: a
calculation that needs the numbered assumption. **Argued**: a reason is given,
not a proof. **Conjectured**: stated without either.

**What kind of result this is (rule 7).** The consumers' rule refers to
prediction: assumption 4 defines them as computing the conditional mean of
the stock and assumption 3 makes their harvest proportional to it. This is a
derivation about *supplied predictors*, at the explanation standard. It
cannot be cited as evidence that prediction arises or is selected. The payoff
does not reward prediction by rule: uptake is mass action and whether a
forecast pays is an output. Result 3 depends entirely on the supplied
forecast, Result 4 by construction, Result 5 inherits it. Result 2 does not
depend on it in kind (the reviewer's algebra: a harvest proportional to the
stock actually met gives the same closed-loop coefficient).

Scope. Results 1 to 4 and 6 assume no heredity, reproduction or variation:
physics alone, with forecasters supplied. In Result 5, 5a and 5b for a fixed
number of readers are physics alone given the assumed law; 5c, 5d and the
free-entry remark in 5b are heredity assumed.

Wording (D015, KL07). Everything is at one temperature. The fuel is the feed.
The load is whatever a consumer maintains with what it takes up. Total uptake
never exceeds the feed (Result 6). What a forecast changes is one consumer's
*share* of a supply fixed from outside, taken from other consumers or from
decay, and the effort spent for it. No net gain is claimed.

## 0. Setting and assumptions

Three quantities are kept apart throughout.

- **Available.** A = I(next stock; everything up to now).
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
2. **An exogenous feed.** f_{t+1} = a f_t + eps_{t+1}, eps independent and
   identically distributed with variance sigma^2, independent of everything
   earlier. Nothing acts on the feed. Write p_t = r x_{t-1} + a f_{t-1}, so
   u_t = p_t + eps_t.
3. **Harvest linear in a forecast.** x_t = u_t - g uhat_t with g >= 0, the
   strength of the feedback (the consumers' aggregate activity). This is the
   first-order response of mass-action uptake to a modulated effort
   (section 4).
4. **Commitment one step ahead.** uhat_t = E[u_t | what the consumer held at
   t - 1].
5. **Classes of consumer by what is held.** (F) the full state, which
   includes the feed itself, so uhat_t = p_t. (R_k) the last k values of the
   public record and nothing else, the feed hidden. (P) a private noisy
   signal s_t = p_t + nu_t.
6. **Mass-action uptake over a harvest window, effort fixed within it.**
   During the window the stock falls as dU/ds = -E U with E the total effort.
7. **A convex cost of effort**, (k/2) times the squared modulation.
8. **The manuscript's reinvestment law** (its Assumptions 2, 4 and 5; K09):
   dq/dt = (eta alpha / l) q (1 - q/Q) - lambda q.
9. **Activity proportional to the trait.** g = chi q for one consumer class,
   g = N chi q for N identical readers of one stock.
10. **Numbers follow return** (heredity). Used in 5c, 5d and the free-entry
    remark of 5b.
11. **A feed that is not anticorrelated**, a >= 0.
12. **Memory is a finite window (Result 3b, 3c).** A consumer of class (R_k)
    holds the last k symbols of the record and cannot keep anything else,
    in particular not its own earlier forecasts. Capability is counted as
    window length.
13. **The feed's conditional mean is linear (Result 3).** E[f_{t+1} | past]
    = a f_t, which assumption 2 gives. With a feed whose conditional mean is
    not linear, a consumer using the best linear forecast is not using the
    conditional mean and assumption 4 fails for it.
14. **Small fluctuations, effort never driven to zero (Result 4, and
    Result 3a at the level of the mass-action model).** Stock fluctuations
    below about a tenth of the mean.
15. **Information shared by the crowd (Result 4).** The consumer's forecast
    is the crowd's, or coarser.

Why this setting is enough to pose the question. The feed has adjustable
predictability (a), the record adjustable lifetime (r), the feedback
adjustable strength (g). A Gaussian variable has no entropy cap, so a
saturation found here is not the finite-alphabet cap of alert C7.

## 1. Result 1: the bound that replaces K01

**Statement (proved; restated mathematics; no assumption beyond a joint
distribution).** Let S_t be a consumer's state, E_t the state of everything
else, and Y_{t+1} any part of the environment one step later. Write
m = I(S_t; E_t) (memory), P = I(E_t; Y_{t+1}) (the environment's one-step
predictability with the consumer acting), and

    T = I(S_t; Y_{t+1} | E_t),

a transfer entropy from consumer to environment *conditional on the full
state of the environment* (not on the target's own past alone). Then

    I(S_t; Y_{t+1})  <=  min{m, P} + T,                               (1.1)
    T  <=  H(S_t | E_t)   for a discrete state,                        (1.2)
    T  <=  I(A_t; Y_{t+1} | E_t)   if S_t acts on Y only through an action A_t.   (1.3)

Proof. I(S; Y) <= I(S; E, Y) = I(S; E) + I(S; Y | E), and
I(S; Y) <= I(S, E; Y) = I(E; Y) + I(S; Y | E).

This is the chain rule. Equivalently, I(S;Y) - I(S;Y|E) is the co-information
of the three variables, which never exceeds a pairwise information. No system
can violate it, so the numerical runs confirm the code and not a physical
claim.

**Reduction to K01.** T = 0 exactly when S_t and Y_{t+1} are independent
given E_t, the manuscript's Assumption 1; (1.1) is then K01. For the feed,
T = 0 whatever the consumers do (I001 item 6; not new).

**The reading, which is what is new to the ledgers.** K01 with the
closed-loop predictability in place of the environment's own, plus the
information the consumer's private state injects. The strength of the
feedback does not enter through T: T is zero for any consumer whose state is
a function of the public record, however hard it harvests. Feedback strength
enters through P, which for the consumers of Result 2 is A(g).

**T is not a quantity of value (derived under assumptions 3, 6, 7; an
illustration, not a check).** A private random component in the harvest
raises T, leaves the covariance of effort with the stock unchanged and costs
effort. In the extreme, a consumer writing a private three-sided coin into
the substrate has q = T = ln 3 with m = P = 0.

**Closed form in the linear Gaussian model (derived under 1 to 5(P)).** With
harvest g phi s_t, phi = Var(p)/(Var(p) + sigma_nu^2):
T = (1/2) ln(1 + g^2 phi^2 sigma_nu^2 / sigma^2).

Check: `check_T1_bound.py`. 4,000 random finite Markov chains with feedback:
(1.1), (1.2) never violated; K01's form exceeded in 2,797, by up to 0.427
nats. Without feedback: K01 never exceeded, T = 0. Linear Gaussian model, 108
parameter sets: the formula for T matches a direct determinant calculation.

## 2. Result 2: the information available, as a function of activity

**Statement (derived under assumptions 1 to 4 and 5(F), Gaussian eps).** Let
c = r(1 - g) and sigma_f^2 = sigma^2/(1 - a^2). Then
p_{t+1} = c p_t + r eps_t + a f_t and

    V_p(g) = Var(p) = [ r^2 sigma^2 + a^2 sigma_f^2 + 2 r a sigma^2
                        + 2 c a^2 (r sigma^2 + a sigma_f^2)/(1 - a c) ] / (1 - c^2),   (2.1)
    A(g) = I(u_{t+1}; everything up to t) = (1/2) ln(1 + V_p(g)/sigma^2).              (2.2)

Derivation. Var(p)(1 - c^2) = Var(w) + 2c Cov(p_t, w_t) with
w_t = r eps_t + a f_t; Cov(p_t, w_t) = a^2 Cov(p_t, f_{t-1}); and
Cov(p_t, f_{t-1}) = (r sigma^2 + a sigma_f^2)/(1 - a c).

Properties.

- (i) **g = 0** gives the undisturbed stock: K01's ceiling. A(0) grows
  without bound as r -> 1.
- (ii) **g = 1** gives V_p = sigma^2 [(r + a)^2 + a^4/(1 - a^2)], finite as
  r -> 1.
- (iii) **A falls as g rises from 0 to 1 (proved under 11).**
- (iv) **A(g) <= A(0) for 0 <= g <= 2 (proved under 11)**, with equality at
  g = 2 when a = 0.
- (v) **Above g = 1 the harvest overcompensates**: a stock forecast above its
  mean is left below it. c is negative and A rises again. In the linear
  model A diverges logarithmically at g_c = 1 + 1/r. The rise is real while
  fluctuations are small. **The divergence is an artefact of linearity**: it
  is the amplitude of a period-two instability that the linear model lets
  grow without limit (Result 6 gives the exact figures for the nonlinear
  model). A second route to more available information is g < 0, harvesting
  less when more is expected, for which c > r and A diverges at g = 1 - 1/r;
  it has a negative valued part under (4.3).

So for 0 < g < 2 consumers that harvest in proportion to a forecast shorten
the correlation time of the stock (|c| < r). The sign follows from mass
balance. Under assumption 6, competing consumers do not stay below 2 (3d).

Check: `check_T2_available.py`. (2.1) against a Lyapunov solve, 2,000 random
parameter sets: relative error 3e-15. (iii), (iv): 625 pairs (a, r), no
exception. a = 0.5, r = 0.9: A = 1.459, 0.709, 0.556, 0.582, 1.109 nats at
g = 0, 0.5, 1, 1.5, 2.

## 3. Result 3: what a competent exploiter leaves (constraint 4)

**3a. At g = 1 the residual is uncorrelated with what its maker held (proved
under 3, 4, 13; known as the orthogonality of a prediction error).**
Cov(x_t, uhat_t) = (1 - g) Var(uhat_t). For g < 1 part of the pattern is
left; for g > 1 it is left with its sign reversed.

**3b. Makers confined to a window of k symbols leave structure at lag k + 1
and nowhere nearer (proved under 1 to 4, 5(R_k), 12, 13, at g = 1).** In the
unique stationary linear equilibrium the weights on x_{t-1}, ..., x_{t-k} are
(r + a, a^2, ..., a^k) and

    x_t = a^(k+1) x_{t-k-1} + eps_t.                                   (3.1)

Proof. With weights b_j on the record net of the carry-over,
(1 - aL)(1 + b_1 L + ... + b_k L^k) x = eps. Orthogonality makes the
autocorrelations at lags 1 to k vanish; the Yule-Walker equations then force
the first k coefficients to vanish; the product must be 1 - a^(k+1) L^(k+1),
so b_j = a^j. The residual splits into k + 1 interleaved chains driven by
disjoint innovations, so it is *independent* of the k held symbols for any
identically distributed independent innovations, Gaussian or not (the
reviewer's observation; R1 part a, four noise laws, largest of 32 dependence
statistics 2.6 standard errors).

What this does and does not give.

- **In terms of memory capacity the depletion-made sequence has one step.**
  In a community of k-symbol makers, a reader of k + 1 symbols recovers
  everything, and so does a reader that keeps three numbers recursively (the
  last two symbols and its own last forecast), because
  f_{t-1} = x_{t-1} + forecast_{t-1} - r x_{t-2} exactly (R4 part d: residual
  variance 0.997 to 1.000 against 1 for full information, at every k). The
  graded sequence of lags exists only for assumption 12's window readers.
  Depletion does not leave higher-order structure intact for later stages:
  it hides the feed one lag deeper in a record the makers' harvest has
  filtered. This agrees with P17 (one further step, almost never a second).
- The rule the archive's relay assigned by hand (record length k writes lag
  k + 1; K22, X11) is reproduced for window readers. That is a property of
  an invertible linear filter read through a finite window, not evidence of
  a ladder.
- For window readers, what is left for one more symbol is
  -(1/2) ln(1 - a^(2k+2)) nats, falling geometrically in k. With a = 0, or
  the feed observed, one symbol suffices and nothing is left (P12's
  sufficiency of the record's balance, derived).
- **Function class.** If the feed's conditional mean is not linear
  (assumption 13 dropped: a hidden two-state signal plus noise), linear
  k-symbol makers leave a residual that a *nonlinear reader of the same
  symbols* predicts: 2 to 9 per cent of its variance out of sample (R1 part
  b: 0.039 for k = 1; 0.091 and 0.020 for k = 2 at two noise levels; 0.093
  with no carry-over). "Unpredictable to the capability that produced it"
  holds only if capability includes the function class.
- The equilibrium presumes each reader's regression accounts for the others'
  harvest rule. Plain best-response iteration is unstable when a^2 > 1/2
  (k = 1; slope -a^2/(1 - a^2)). Whether consumers would reach it is not
  shown.

**3c. Each stage is bounded by the untouched stock (proved under 1 to 4,
5(R_k), 11, 12, 13).** For every k, Var(uhat) <= V_p(0), since
Var(u) = (r^2 + 2ra) Var(x_k) + sigma_f^2. This is a bound on a rate at each
stage. Nothing is summed, and one natural sum is not bounded this way: the
gains to the first reader of k + 1 symbols entering a k-community, added over
all k with no carry-over, are 6.11 sigma^2 at a = 0.9 against 4.26 for the
feed's predictable variance (R4 part d). Those gains are successive and each
disappears when the community catches up.

With carry-over, a community with a shorter window meets a *more* predictable
stock (forecast variance 9.42, 8.32, 7.77 sigma^2 for k = 1, 2, 3 against
6.69 for full information, at a = r = 0.9): K22's frozen-history finding and
P09, derived.

**3d. g = 1 is the sole owner's optimum, not where competitors stop
(derived under 3, 6, 14; the reviewer's algebra, R4 part f).** Summed over
all consumers, the part of total uptake attributable to forecasts is
proportional to g(1 - g/2) at a given forecast variance: greatest at g = 1,
zero at g = 2. A single owner of the stock stops at the whitening point.
Competing mass-action consumers each still secure a larger share until
g = 1/theta, about twice that (Result 4), where the residual carries the
pattern reversed at full strength and, for a = 0, the record is exactly as
predictable as the untouched stock. With sequential access they would stop
at g = 1.

**Answer to constraint 4.** True only at one level of activity and for a
restricted class. At g = 1, with a feed whose conditional mean is linear, the
residual is independent of what its maker held. g = 1 is what a sole owner
would choose; competing mass-action consumers go on to about twice that
activity and leave the pattern reversed. Structure for a greater capability:
in terms of window length, at the next lag and geometrically shrinking; in
terms of memory capacity, one step, after which a reader of one more symbol
or of three recursively kept numbers has everything; in terms of function
class, a nonlinear reader of the same symbols predicts 2 to 9 per cent of the
residual when the feed's conditional mean is not linear. Each stage carries
no more than the untouched stock offered.

Check: `check_T3_whitening.py`. Part (a) now simulates the primitive
recursions: slopes +0.702, -0.001, -0.700, +0.196 against 0.7, 0, -0.7, 0.2,
each within 1.2 standard errors. (3.1), the weights and Var(x) to 1e-15
for twelve (a, r, k); a simulated series at a = 0.8, k = 2 has
autocorrelations -0.0004, +0.0011, +0.5115 at lags 1 to 3 (a^3 = 0.512;
standard error 0.0016).

### Information ratchets (Boyd, Mandal and Crutchfield 2017)

Reading levels, from the review: the reviewer read directly, in a text
extract of the preprint (arXiv:1609.05353, 11 March 2017), the abstract, the
introduction with equations 1 to 3, section III B and C around equations 7 to
12, the opening of IV A and the closing discussion of chained ratchets; the
conclusion and Appendix A through a tool's summary. Appendix B, which holds
the proof of the main inequality, was read by nobody. My own reading was the
repository's note and a tool's summary of the first third.

What the paper supports. (i) For finite-state ratchets the average work per
symbol is at most kT ln 2 times the output entropy rate minus the input
entropy rate; finite ratchets do not reach the bound. (ii) A memoryless
ratchet uses only single-symbol statistics. (iii) By data processing, a
memoryless ratchet cannot increase the information each symbol shares with
its past; the conclusion says such ratchets can only destroy temporal
correlations (the inequality allows equality). (iv) A chain of ratchets is
proposed and not analysed; copies of the optimal memoryless ratchet in series
need not approach the bound.

Consequences. "A lower-memory stage leaves higher-order structure intact" is
**not supported** by the paper. The bounded total is: applying (i) stage by
stage, for stages that are finite ratchets with stationary inputs, the works
telescope to at most kT ln 2 times the tape's redundancy (my inference; not
stated in what was read). Fuel and load there: the tape's redundancy is the
free energy spent, a work store receives it, one heat bath; K31's
"correlation as fuel" and D015's first reading. For the sequence not to end,
a stage would have to lower the entropy rate, which by (i) costs at least
what a later stage could recover, or structure must be resupplied from
outside.

## 4. Result 4: what is valued

**Statement (derived under assumptions 3, 6, 7, 14, 15; first order in the
fluctuations).** Let Ebar be the mean total effort over a window,
phi(E) = (1 - e^(-E))/E, and

    theta(Ebar) = -phi'(Ebar)/phi(Ebar) = 1/Ebar - 1/(e^Ebar - 1),      (4.1)

which is 1/2 as Ebar -> 0. Then

    residual:  x = e^(-Ebar) (u - g uhat),     r = r0 e^(-Ebar),       (4.2)
    valued part of a consumer's uptake per unit of its own modulation,
    for a forecast the crowd shares:
        Var(uhat) phi(Ebar) (1 - theta g),                              (4.3)
    and in general, for a consumer whose forecast refines the crowd's:
        phi(Ebar) [ Var(own forecast) - theta g Var(crowd's forecast) ].   (4.3')

With the cost of assumption 7, a consumer holding q nats of shared
information secures at best

    w(q, g) = phi^2 (1 - theta g)^2 Var_g(u) (1 - e^(-2q)) / (2k)   for theta g < 1.   (4.4)

Derivation. A consumer's uptake is (its effort) x U x phi(E). The
second-order terms containing its own modulation are its covariance with the
stock, times phi, and its covariance with the others' total modulation, times
the mean stock and phi'. For shared information the second covariance is g
times its own forecast variance, which gives (4.3). Replacing the forecast by
an independent copy of equal variance removes exactly this part.

What it says, and its limits.

- theta is derived from the kinetics. phi is the catch equation of fisheries
  and theta the elasticity of catch per unit effort with respect to total
  effort.
- **For shared information** the valued part is zero at g = 1/theta while
  available and held information are positive.
- **Information the crowd lacks keeps its value** (4.3'; R4 part c, exact
  quadrature): at the crowd's g = 1/theta, a consumer with as much private
  forecast variance again keeps 0.500 of the undisturbed value per unit, one
  with nine times as much keeps 0.900. The crowd's activity does not remove
  the reason to know more than the crowd.
- **1/theta < g_c = 1 + e^Ebar/r0 (proved; the reviewer's proof).** For
  r0 = 1 the inequality is equivalent to Ebar < sinh Ebar; smaller r0 only
  helps. To first order, activity that still secures a share stops short of
  the linear instability.
- **Only at small fluctuations (assumption 14; R2).** At a stock fluctuation
  of 2 per cent of the mean everything agrees with (4.2), (4.3) to 0.01. At
  about 10 per cent the value at g = 2 is 0.142 of its undisturbed size
  against a predicted 0.033 and stays positive to g of about 3.8, beyond
  both 1/theta and g_c. At 32 to 41 per cent effort is at zero on 15 to 42
  per cent of steps and the formulas are off by 0.09 to 0.15. Once
  fluctuations reach a tenth of the mean, clipping of effort at zero relieves
  the crowding.
- The return coefficient (1 - theta g)^2 Var_g(u) never exceeds its
  undisturbed value on 0 <= g <= 1/theta (175 parameter sets).

Check: `check_T4_value.py` (exact nonlinear uptake by Gauss-Hermite
quadrature against (4.2), (4.3), agreement to 5e-4 and 1.4e-3 at fluctuations
of 0.2% and 2%); `sim_K14_nonlinear.py` compares the simulated share per unit
of modulation with (1 - theta g) V_p(g)/V_p(0) for g <= 2 in both geometries
(agreement to 0.01); `check_T5b_range.py`.

## 5. Result 5: K09's law when the consumers produce its ceiling

Take the manuscript's law (assumption 8) and replace its two constants by the
functions derived above, with activity tied to the trait by assumption 9:

    dq/dt = lambda q [ R(g) (1 - q/Q(g)) - 1 ],   g = chi q,           (5.1)
    Q(g) = A(g),   R(g) = R0 (1 - theta g)_+^2 Var_g(u)/Var_0(u),   R0 = eta alpha0/(l lambda).

chi = 0 is K09 exactly. Fixed points satisfy q* = Q(g*)(1 - 1/R(g*)),
g* = chi q*.

**5a. Classification within the linear regime (derived under 1 to 9, 14,
15).**

- **Threshold.** Unchanged: a positive fixed point exists exactly when
  R0 > 1. K15's caveat carries over.
- **With mass-action crowding**: every fixed point has g* < 1/theta < g_c.
  For g* <= 2 it is below K09's value with undisturbed parameters,
  q* <= Q(0)(1 - 1/R0). The fixed point is finite. This much is inherited
  and not derived: the logistic factor guarantees q* < Q, so the only
  content is that Q is bounded where the return is positive.
- **With crowding switched off** (theta = 0, the instantaneous split;
  hypothetical): in the linear model R(g) and Q(g) diverge together at g_c
  and the trait runs to the edge of the linear model.

**Both branches saturate; the earlier attribution is withdrawn.** The first
version of this file named assumption 6 as the assumption responsible for
saturation. The review shows that is wrong as worded (R3): with crowding
removed and nothing else changed, the nonlinear model still settles at a
finite state. Exact information about the next stock rises from 1.01 nats to
a peak of 2.57 at g = 3 and is 1.09 for every g from 6 to 200, back at the
undisturbed level. With a feed fluctuation of 20 per cent in place of 5 the
peak is 1.19. Closing (5.1) on the measured functions gives a finite stable
fixed point for every return number and chi tried. What crowding decides is
**which cap binds**: with it, the loop stays in the linear regime at a fixed
point below K09's; without it, the loop can jump to a second finite state
whose level is set by the non-negativity of the stock and the noise in the
supply.

**5b. Public record (derived under 1 to 9; physics alone for fixed N).** With
N *identical* readers of one stock, g = N chi q: as N grows the fixed point
moves to R(g*) = 1, K09's threshold, total activity tending to the root of
R(g) = 1 and each trait falling as 1/N. With readers that are not identical
this is competitive exclusion (R4 part b: of three types with return numbers
20, 10 and 5, only the best keeps a positive trait for large N, and total
activity goes to the value at which that type alone sits at threshold). With
numbers that follow return (assumption 10; heredity assumed) the same end
point is approached by entry. This is open-access dissipation of a rent.

**5c. K10's optimum (computed; heredity assumed, as K10 is).** With the
consumer-produced ceiling the best reinvested fraction at return number 4
moves from K10's 0.500 to 0.485 and the net return there falls from 0.365 to
0.042, 0.012, 0.002 (units of alpha0) for chi = 0.5, 2, 10.

**5d. Fixed supply in the law (heredity assumed).** Holding the lineage's
return at a constant makes net return largest at zero reinvestment by
construction; this is K14's observation and no check of it is claimed here.
The interior optimum of 5c reflects a share that grows with the trait, not a
supply that grows.

Limits of 5.

- The law and assumption 9 are assumed. Assumption 9 contradicts the model's
  own incentives at large q: with the cost of assumption 7 each consumer's
  best modulation is phi(1 - theta g)/k, so aggregate activity is bounded by
  G/(1 + theta G) whatever q is. Letting g grow with q without limit is what
  lets the no-crowding branch run.
- The quoted fixed points belong to the logistic form. With the model's own
  concave return (4.4) the threshold and classification are the same and the
  values similar (0.078, 0.345, 0.781 against 0.081, 0.323, 0.637 at return
  numbers 1.5, 4, 20, chi = 0.5), but several then sit at the ceiling A(g)
  (R4 part a).
- "Private" means a class that does not share its stock with other classes.
  Its members still take each other's activity as given. A sole owner would
  internalise its own depletion.
- Uniqueness: one fixed point in 400 random sets with theta in [1/2, 1] and
  in 400 with theta and r tied by mass action (R4 part e); two stable ones
  at return number 10^6, chi = 2.
- For 2 < g < 1/theta, which exists when mean effort is not small, A(g)
  exceeds A(0) in 40 of 175 parameter sets, by at most 0.20 nats, with the
  return coefficient near zero. The pre-registered A(g) <= A(0) over the
  whole reachable range is false there.

Check: `check_T5_law.py`, `check_T5b_range.py`.

## 6. Result 6: the fixed supply

**Statement (proved; mass balance; not new).** Let the stock obey
U_{t+1} = r0 (1 - h_t) U_t + F_{t+1} with harvested fraction 0 <= h_t <= 1
and mean feed phi_F. In a stationary state with finite means,

    W = phi_F h_w / (1 - r0 (1 - h_w)),   h_w = E[h U]/E[U] = E[h] + Cov(h, U)/E[U],   (6.1)

so W <= phi_F. A forecast changes total uptake only through Cov(h, U); the
rest of any change is a change in mean effort, which needs no information.
This is an identity. "Uptake never exceeded the feed" in a simulator that
conserves mass tests nothing and is no longer reported as a check.

**The nonlinear model beyond the instability** (`sim_K14_nonlinear.py`,
revised: exact information as an entropy difference, the method of R3;
r0 = 0.95, mean effort 0.2, a = 0.5, feed fluctuation 5%; instability at
g_c = 2.29).

| Instantaneous split (no crowding) | g = 0 | g = 3 | g = 6 and above |
| --- | --- | --- | --- |
| Exact information about the next stock, nats | 1.01 | 2.57 (R3; 2.54 in the revised script) | 1.09 |
| One consumer's share per unit of modulation, relative | 1 | about 27 | 18.4 |
| Total uptake over feed | 0.816 | 0.909 | 0.975 |
| of which due to forecasts | 0.000 | 0.017 | 0.023 |

The two figures for g = 3 differ because the boom-and-bust state is sensitive
to rounding (the two scripts multiply in a different order). The factor of
about 27 is a redistribution: it is one consumer's share of a fixed supply,
taken from other consumers and from decay, in a run where forecasts add 0.017
of the feed in total. With mass action the same g gives a negative share per
unit of modulation (-0.9). The first version reported a Gaussian-equivalent
information (2.61, then 2.40 beyond g = 6); it is an upper bound and wrong
once the stock is bimodal.

So with crowding removed, what there is to know rises to a bounded level and
returns to about its undisturbed value, the private share from modulation
rises, and what the consumers jointly secure because of forecasts is about
two per cent of a supply that was there all along.

## 7. Relation to Lee, Flack and Krakauer 2024 (KL03)

Does not reduce to it and does not contradict it; it supplies a sign their
model chooses.

- In their model the organism's effect on the environment's persistence is a
  rule with a sign parameter. Here, for competing consumers with 0 < g < 2,
  mass balance gives the destabilising sign. Their ratchet toward longer
  memory under private returns has no counterpart among competing consumers
  here. A sole owner here has no reason to stabilise either, for a different
  reason: the stock has no growth of its own, so leaving it has no return
  (the reviewer's correction).
- The public case ends with no surplus in both, for opposite reasons: there,
  free riders enjoy a benefit; here the shared effect is a cost.
- Their square-root law is not reproduced or tested.
- Like theirs, this model contains no growth of reach.

## 8. Where the derivation stops

1. **Space.** Not attempted. Two questions to carry into it: whether
   crowding weakens when it is local, and (from 4.3') whether transport keeps
   supplying information that is private to where a consumer is.
2. **Result 5 rests on an assumed law and on assumption 9**, which the
   model's own incentives contradict at large q.
3. **Beyond the linear regime** there are simulations (mine and R2, R3), no
   analysis. The level of the second finite state is not derived.
4. **Learning.** Whether consumers reach the equilibrium of 3b is not shown.
5. **A bound on held information in terms of memory alone**, beyond (1.1),
   was not found; (1.1) is tight.
6. **Nothing lets a forecast open access to supply the undisturbed
   environment did not offer.** This is a no-go for a fixed, well-mixed
   supply with supplied forecasters, not for self-reinforcement in general.
