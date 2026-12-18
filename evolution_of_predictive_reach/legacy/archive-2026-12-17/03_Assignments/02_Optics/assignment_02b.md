# 02b · when a dimmer pulse makes two more bits worth more

*for jared and astra · 17 december 2026 · §§ 1.1–1.3, 3.2–3.3 and 6.4 · independent theoretical calculation, pending review*

**yes, at one output of an interferometer.** an early controller earns work by predicting a pulse. for a later receiver, the extra work earned by going from two to four predictive bits is then **4.61% greater** than after equally frequent and equally strong uninformed actions. the early controller takes energy out, but it also weakens the interference that had concentrated most of the remaining energy in one spatial pattern. the receiver now has two substantial amplitudes to predict.

**both later returns fall.** the less informed receiver loses more. the result is local enough that giving both rivals a quarter of the light from the other output reverses it. i would count this as a possible increase in the value of precision under restricted access. it gives little reason to expect expansion of the total resources a community can exploit.

## what led to this test

i looked for wake steering, photonic feedback, phase-sensitive work extraction and optical mode sorting. the simplest rival explanation was that the first device merely changed how much energy reached the second. if the same amount of light with a different distribution across modes gave the same premium for extra information, that explanation would survive.

| published case | cue, future and comparison | what it settles |
| --- | --- | --- |
| [howland, lele and dabiri, 2019](https://doi.org/10.1073/pnas.1903680116), field experiment design, fig. 3 and table 1 | wind direction and the wake reaching later turbines. one set of upstream yaw offsets versus historical operation | measured farm power changes. to price the downstream forecast we would need responses across alternative downstream settings under both wake histories. |
| [zanin et al., 2022](https://quantum-journal.org/papers/q-2022-09-20-810/pdf/), fig. 2d, pp. 7–8, eq. 6 | a detector click precedes light arriving at a switch through 152 m of fibre. active routing versus fixed switch positions | a real propagation interval and a corrected difference in photon counts. the latter leaves usable work per decision open. |
| [opatrný, misra and kurizki, 2021](https://doi.org/10.1103/PhysRevLett.127.040602), [preprint](https://arxiv.org/pdf/2106.09653), pp. 1–4, eqs. 1–2 and figs. 1–2 | a tap estimates the amplitude of the transmitted field. a displacement towards zero transfers energy into a coherent working mode | the proposed device has a signed work account and a field left over. the authors discuss repeated extraction on p. 2. i chose this case because even a rival using arbitrary randomized estimates can be bounded. |

the papers supply individual ingredients. the two controllers, their placement, budgets and noise levels, and every comparison below are my model. the case is classical and assumes bright fields. it makes no claim about a measured engine or the optimal use of a quantum state.

## what each controller can do

a pulse has two spatial patterns, each with two amplitudes, called quadratures, relative to carrier waves a quarter cycle apart. these four real numbers describe the field in a known pulse envelope. a field with coordinates $z$ carries energy $E\|z\|^2$, where $E$ is a common energy unit. successive pulses are independent.

both controllers can subtract any chosen amplitude vector $d$ from their incoming field. the gross work credited to the controller's coherent reservoir is

$$
W/E=\|z\|^2-\|z-d\|^2=2z\cdot d-\|d\|^2.
$$

this includes energy supplied on bad guesses. physically, an ideal displacement is the limit of mixing with a large coherent field at a nearly transmitting beam splitter. mixing amplitude $d/B$ with a reference of amplitude $B$ gives the desired shift as $B$ grows, with the complementary output taking the energy difference. i assume reversible control of the reference. passive heating, squeezing and additional measurements are outside the action set.

each station taps 10% of incident power for a reading. matched delay paths give it time to program the displacement before the rest arrives. the later decision concerns the **four incoming amplitudes at its actuator before its own displacement**. write these as $\sqrt t\,Y$, with $t=0.9$ and $Y$ the field before the tap. the reading is $Y$ plus independent gaussian noise of variance $0.01$ per coordinate in these units. the budget is mutual information about $Y$ in the entire state retained at commitment, including the programmed action, timing, inherited settings and any accessible random seed. raw readings can be discarded. neither upstream commands nor the other output are routed to this station. the fixed clock carries no pulse-specific information. prediction here means anticipating the arrival of a field already in flight. removing the delay and allowing immediate response would erase the distinction from reactive control.

the lower budget matches the first device's two predictive bits per pulse. the higher budget doubles that precision allowance to four. these are noisy analog records, with no restriction to four or sixteen messages. the change permits finer simultaneous estimates of the same amplitudes. no new kind of sensor or new class of event is needed.

## what the first device leaves behind

after the first tap, split the light into arms $X$ and $aX$, where $X$ has four independent standard normal coordinates. use $a=1/3$, a 90 to 10 power split. [varghese et al., 2007](https://doi.org/10.1117/1.2714795), fig. 2 and § 3, use this split and a balanced recombiner for interferometric measurements. [töppel et al., 2014](https://arxiv.org/pdf/1401.1543), fig. 4d and appendix b, pp. 19–20, eqs. 2.1–2.5, show how an extra reflection gives opposite signs to the two first-order hermite–gaussian patterns. i combine these choices. the published mode sorter itself uses balanced arms, a consequential difference tested below.

the first device acts only on the weak arm. it uses the tap to predict the field that will reach its actuator after the delay. its retained estimate is $S=(X+N)/2$, with independent standard normal noise $N$. this is the conditional mean of $X$ given $X+N$. each coordinate carries half a bit and has variance $1/2$. subtracting $aS$ maximizes mean work given that record. compare three histories.

- **forecast.** use the current record. the first reservoir gains $4a^2E/2=2E/9$ on average. the weak field left behind is $a(X-N)/2$.
- **sham.** use a fresh independent draw from the same command distribution. the entire pattern of actuator use is matched in law. the reservoir supplies $2E/9$.
- **idle.** keep the tap, omit the shift. this earns zero, the best blind return since the cross term in the work formula averages to zero for any independent command.

write $U$ for the weak field after acting. for each spatial pattern $s=+1,-1$, recombination gives $Y_s=(X_s+sU_s)/\sqrt2$ and a second output with the opposite sign. let $q$ be the variance of a coordinate of $U$ and $k$ its covariance with the corresponding $X$. the two quadratures of pattern $s$ each have variance $v_s=(1+q)/2+sk$.

| earlier action | $q$ | $k$ | $v_+$ | $v_-$ |
| --- | ---: | ---: | ---: | ---: |
| sham | $1/6$ | $1/3$ | $11/12$ | $1/4$ |
| forecast | $1/18$ | $1/6$ | $25/36$ | $13/36$ |
| idle | $1/9$ | $1/3$ | $8/9$ | $2/9$ |

the dim pattern brightens because the two fields cancel less completely. the bright pattern loses more than the dim one gains. the mean source energy per pulse is $4(1+a^2)E/t$. on average after the first tap, the first reservoir's signed work plus the energy of both output beams equals $4(1+a^2)E$. at the receiver the tap, reservoir gain and residual field account for its beam. the two reservoirs are separate.

## best returns at commitment

for any retained record $M$, the optimal shift is $\sqrt t\,\mathbb E[Y\mid M]$. let $D_i$ denote the mean squared error of that conditional estimate of coordinate $i$, whose variance is $v_i$. the gaussian maximum-entropy bound on each error and subadditivity of conditional entropy give

$$
R\ \geq I(Y\mathbin{;}M)\ \geq \tfrac12\sum_i\log_2(v_i/D_i),
\qquad W^*/E=t\sum_i(v_i-D_i)
$$

where the work expression uses the best shift for that record. minimizing total error subject to this bound makes all active errors equal, $D_i=\min(v_i,\theta)$. this is gaussian reverse water-filling, as in [cover and thomas, 2nd ed.](https://pages.hmc.edu/ruye/book2/ElementsofInformationTheory.pdf), theorem 10.3.3, eqs. 10.51–10.52. the resulting work is an **upper bound** even with additional cues if their predictive information counts.

**attainment** follows without long blocks of pulses. for $v_i>\theta$, add independent noise to the reading until total noise variance is $v_i\theta/(v_i-\theta)$. keep only the conditional estimate, obtained by multiplying by $1-\theta/v_i$. discard inactive readings. the required total variance exceeds $0.01$ in all reported tests. the randomization must leave no separate seed accessible at commitment. this construction attains both the entropy bound and the work bound.

here each variance occurs twice. put $g=\sqrt{v_+v_-}$. both patterns are active or just at threshold because $v_+/v_-\leq 2^R$ in this table, so $\theta=g2^{-R/2}$ and $W^*/E=t[2(v_++v_-)-4\theta]$.

| earlier history | best at 2 bits | best at 4 bits | extra work |
| --- | ---: | ---: | ---: |
| 0 · sham | 1.238316 | 1.669158 | 0.430842 |
| 1 · forecast | 0.998612 | 1.449306 | 0.450694 |
| idle | 1.200000 | 1.600000 | 0.400000 |

*expected gross work per pulse in units of $E$. figures rounded after calculation.*

the extra return grows by **$0.019852E$** against the sham. the lower return drops by $0.239703E$, the higher by $0.219852E$. the two-bit rival already reallocates its budget, spending 0.063 bits on the dim pattern after the sham and 0.528 after informed extraction. the four-bit receiver spends another bit on each pattern, halving every active error. the premium is therefore proportional to the geometric mean of the two variances. that mean rises even while their sum falls. a two-bit record cannot achieve those errors simultaneously.

## what survives a challenge

**the physical clock.** with a known envelope and no new reading, the best displacement follows that envelope point by point. stopping the meter after fraction $p$ of pulse energy has passed shows $pW^*$. a receiver that waits that long can recover at most $(1-p)W^*$ from the remainder. after passage it can recover nothing from this pulse. at a fixed repetition period the full-pulse comparison carries over to mean power. extra storage or a detector that updates during passage would change the task.

**the simplest competing mechanism.** passively halve the weak arm's power instead of extracting work. exactly as much light reaches the later station as after the forecast, but the extra return is $0.425E$. add a fixed phase delay of $\pi/4$ to that attenuator and the receiver sees precisely the forecast history's gaussian distribution. the cross term is now $a\cos(\pi/4)/\sqrt2=a/2$. this blind optical arrangement reproduces the entire opportunity while dumping the removed energy. observing the downstream advantage alone could never establish the upstream cause.

**geometry.** a fixed relative phase $\phi$ multiplies $k$ by $\cos\phi$ in the variance formula. at the chosen split the extra return $tgE$ exceeds that under sham exactly when $\cos^2\phi>20/27$, about $30.61^\circ$ either side of perfect constructive or destructive interference. at zero phase the increase holds for every $0<a\leq1/3$, since the difference in squared geometric means before common rescaling is $a^2(1/2-a^2)/2$. restoring balanced arms at fixed external supply gives extra returns of $0.437500E$ after sham and $0.282992E$ after forecast. here the lower budget can focus entirely on one pattern. the general error rule above still applies. to keep source power fixed as $a$ changes, multiply all field variances by $(1+1/9)/(1+a^2)$.

**the test that changed my assessment most was opening the other port.** allow joint reception of the first beam and a power fraction $f$ of the second, keeping total predictive bits fixed. at zero phase each pair of corresponding coordinates has covariance

$$
\begin{pmatrix}
v_s & \sqrt f(1-q)/2 \\
\sqrt f(1-q)/2 & f v_{-s}
\end{pmatrix}.
$$

use its eigenvalues in the same optimization, twice for each pattern. both budgets get the same enlarged apparatus and accessible beams within each history.

| second beam available | extra after sham | extra after forecast | extra after idle |
| --- | ---: | ---: | ---: |
| 10% | 0.495973 | 0.499592 | 0.479166 |
| 25% | 0.591806 | 0.572395 | 0.583095 |
| 100% | 1.005234 | 0.925694 | 1.000000 |

the sign crosses near $f=0.122157$ against sham and $0.191296$ against idle. with both beams, the combiner can be undone. the receiver can concentrate on the strongest combinations of the two arms. the leading variance then falls from $(7+\sqrt{41})/12$ to $(19+\sqrt{325})/36$, each repeated four times. at both budgets, spending everything on these four coordinates is optimal.

## decision for jared and astra

**require an independent reason the missing output stays inaccessible before treating this as a candidate for emergence.** if it is irreversibly lost, the local premium warrants testing. if both outputs can be collected, this case points the other way. no first-stage surplus reaches the second device here. detection, phase stabilization, resetting and control costs remain unpriced. an increase in the incremental cost of precision exceeding $0.019852E$ between histories would erase the economic advantage against sham. neither net operation nor self-financing follows.

to reproduce the calculation, run `python3 assignment_02b_check.py` with the standard library. the check solves for the common error, constructs the noisy estimates, verifies their information and signed work, then checks the one-port optima separately on a grid of 0.0001-bit allocations. it also brackets the two crossings. all results are deterministic.
