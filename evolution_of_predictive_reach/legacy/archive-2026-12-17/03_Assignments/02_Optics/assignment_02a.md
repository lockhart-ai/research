# 02a · when drawing work from a pulse makes its strength worth knowing

*independent memo for jared and astra · 17 december 2026 · programme §§ 1.1–1.3, 3.2–3.3 and 6.4*

**yes, within a model of two optical receivers.** the first receiver uses the sign of a passing field to gain work. that leaves some pulses weak enough for the next receiver to benefit from predicting their magnitude as well. the extra return to a second predictive bit rises by **at least 0.00925 units of work per pulse** in the ideal displacement limit, relative to equally frequent displacements of the same size made blindly. this includes a bound against every randomized one-bit strategy available to the second receiver.

**both later returns fall.** knowing more softens the loss. the first success changes which distinctions matter for a limited actuator. the source already encoded those distinctions. the result is a provisional physical possibility, with a reversal when the actuator range changes. no experiment cited here measures this comparison.

## where to look

i searched for “wake steering fixed angles”, “photonic maxwell's demon”, “work by observation and feedforward”, “sequential work extraction” and “4-pam coherent states”. three cases gave different parts of the test.

| case and primary source | cue, event and return | strongest comparison available there and missing link |
| --- | --- | --- |
| [fleming et al. (2021)](https://doi.org/10.5194/wes-6-1521-2021), §2 and figs. 7–8 | wind direction indicates where the wake will go. upstream yaw changes measured downstream energy ratios. | fixed offsets separate wake effects from tracking. ten-minute averages leave the best forecast-dependent response of the later turbine open. |
| [vidrighin et al. (2016)](https://lims.ac.uk/documents/paper-photonic-maxwells-demon.pdf#page=2), pp. 050401-2–4, figs. 1–2 | weak detections indicate a later intensity imbalance. photodiodes charge a capacitor. | the sign of measured voltage was switched in data analysis and compared with ignoring the readings. the final detectors absorb the light, leaving no measured second harvest. |
| [opatrný, misra and kurizki (2021)](https://arxiv.org/pdf/2106.09653#page=4), figs. 1–2, supplement eqs. (a.10)–(a.15) | a measurement on a small split-off beam guides a displacement of the remaining field. a coherent working mode gains energy. | they analyze displacement and further extraction by unsqueezing for thermal input. the explicit surviving field lets us pose the second decision with the same operation. |

i chose the third mechanism. i supply the two receivers, the limited coupling, a modulated input in place of thermal noise and the comparison below. the alphabet comes from an independent communication problem in [dalla pozza and pierobon (2015)](https://arxiv.org/pdf/1504.04908#page=6), §iv.b and figs. 2–3. the four equally likely signed amplitudes make it possible to bound the best rival directly.

## one task at both stations

**competing explanation.** any disturbance might weaken a few pulses enough to make strength matter. if a random displacement of the same size raises the gap just as much, the use of the forecast has explained nothing further.

each incoming pulse is an independent coherent optical state with real amplitude $A S$ relative to a common phase reference, where $S$ is uniform on $-3,-1,1,3$. the negative sign is a phase difference of half a cycle. take one work unit to be $E_0=\hbar\omega A^2$. the source delivers mean optical energy $5E_0$ per pulse above vacuum.

at each receiver, a small tap goes to a phase-sensitive detector. the main pulse travels a longer path. before it arrives, set a weak optical coupler to transfer energy between the pulse and a bright coherent working mode. **the future event is the signed amplitude $X$ arriving at that coupler, before the chosen interaction.** the forecast uses propagation of an already prepared signal. a sign threshold on the phase-sensitive reading suffices for the first forecast.

start with the bright-field limit in which the tap resolves the alternatives with negligible loss. a real displacement $u$ leaves amplitude $X-u$, in units of $A$. the range is $|u|\le d$, set by the reference amplitude and maximum mixing angle. the working mode gains

$$
w(X,u)=X^2-(X-u)^2=2Xu-u^2.
$$

this follows from energy conservation. the fixed working mode and adjustable mixing angle define the actuator. a wrong sign can cost work. the finite optical calculation below checks this limit. neither receiver can change the source, recirculate a passing pulse, replace the coupler with an absorber or add more stages.

the two budgets are **one and two bits per pulse**. one can preserve the binary phase. two can also preserve which of two strengths arrived. allow any record $M$ with $I(X;M)$ within budget at commitment, including settings, schedules and any inherited cues. the raw tap reading is consumed or discarded before commitment. only the retained record drives the coupler. clocks carry no symbol information and the first receiver sends no separate message. the same tap, delay, reference, coupling range and work account apply to both later budgets. each history has its own optimized later policy. by data processing $I(X;U)\le I(X;M)$ for the chosen setting $U$. the bound below even allows arbitrary channels from the true amplitude to that setting.

## what is left for the next receiver?

set $d=0.6$ at both stations. with full knowledge of $x$, the optimum is $u_*(x)=\max(-d,\min(x,d))$. initially every pulse is above the limit in magnitude. the sign alone therefore achieves the absolute optimum. the first receiver uses $d\,\mathrm{sgn}(S)$ and earns $2d\,\mathbb E|S|-d^2=2.04$. it would have reason to do this even with no successor.

in history 0 a fair independent coin chooses the sign of the same displacement. this matches the setting distribution and switching frequency, including the reference supplied. the first working mode loses $0.36$. that debit explains why more energy travels downstream. history 1 uses the actual sign. all entries below are mean work in $E_0$ per pulse. intervals round outwards.

| first action | later magnitudes, equally likely within each row | best later return $L$ at one bit | best later return $H$ at two bits | $H-L$ |
| --- | --- | ---: | ---: | ---: |
| 0 · random sign | 0.4, 1.6, 2.4, 3.6 | 2.040000 to 2.040373 | 2.050000 | 0.009627 to 0.010000 |
| 1 · informed sign | 0.4, 2.4 | 1.320000 to 1.320745 | 1.340000 | 0.019255 to 0.020000 |
| additional control · idle | 1, 3 | 2.040000 | 2.040000 | 0 |

two bits suffice even in history 0 because only four optimal settings occur, $\pm0.4$ and $\pm0.6$. the sign rule attains the left end of both $L$ intervals. on a pulse of magnitude $0.4$ it earns $0.12$, while matching the magnitude earns $0.16$. the extra $0.04$ comes from leaving less light in the outgoing beam. both choices deliver positive work. the frequency of these small pulses doubles from one quarter to one half.

the difference between the two gaps lies between **0.009255 and 0.010373**. the higher return falls by 0.71 and the lower by about 0.72. there is no expansion in the second receiver’s absolute access. across the two stations at high budget, history 1 delivers $2.04+1.34=3.38$, leaving 1.62. history 0 delivers $-0.36+2.05=1.69$, leaving 3.31. each account totals 5. reference energy is credited only through its change. the first receiver keeps its proceeds. the second needs no transfer from it. detector illumination, resetting, switching and construction costs are outside these gross returns, so financing the second capability remains open.

## could one bit be used more cleverly?

a randomized record could occasionally give up phase accuracy to encode strength. counting the two possible signs would miss such strategies. here is my bound on their gain.

write $r(x,u)=w(x,u_*(x))-w(x,u)$ for forgone work. let $\lambda=0.06$ and let $z_x=3.8$ for $|x|=0.4$ and $2$ otherwise. for either history, with its own probabilities $p_x$, the following inequality holds over the entire action interval.

$$
\sum_x p_x z_x \exp[-r(x,u)/\lambda]\le 1.
$$

to check it, use symmetry and divide $[0,0.6]$ at $0.1,0.55,0.59,0.599$. for each term separately, use the point in the subinterval closest to $x$, where that term is largest. replace $e^{-v}$ by the upper bound $(1+v/64)^{-64}$. the largest resulting sums are below 0.99634 for history 0 and 0.99286 for history 1.

normalize those exponential weights using the actual $u$. nonnegative relative entropy of the posterior $p(x\mid u)$ against these normalized weights gives

$$
I_{\rm nats}(X;U)\ge \mathbb E\ln z_X-\mathbb E r/\lambda .
$$

since $I_{\rm nats}\le\ln2$, a one-bit policy forgoes at least $0.06\,\Pr(|X|=0.4)\ln(1.9)$ relative to $H$. subtracting this lower bound on loss gives the upper bounds on $L$. this covers waiting without a fresh observation, skipping, randomization and reallocating bits across independent pulses on average. for the last case, sum the inequalities and use $\sum_i I(X_i;U_i)\le I(X^n;U^n)$.

## what could erase the effect?

**the decisive test was changing the coupling range.** for $d\le 0.5$ even the weakest residue stays at or above the limit. all gaps vanish. for $0.5<d<1$ the informed gap is strictly positive against idle. the four distinct optimal actions $\pm(1-d),\pm d$ are equiprobable and require two bits for perfect choice.

**in fact, throughout $0.5<d\le0.6$ the informed gap beats every independent first displacement in range.** put $\delta=2d-1$. for a given blind setting at most one of the four source symbols can leave a magnitude below $d$, by at most $\delta$. averaging over settings, the later sign rule loses at most $\delta^2/4$. the informed gap is at least $0.75\ln(1.9)\,\delta^2$, about $0.481\,\delta^2$.

to see why the bound extends, use the same weights for weak and strong residues and set $\lambda=1.5\delta^2$. by symmetry take $u\ge0$ and write $t=(d-u)/\delta$. the weak residues have regrets divided by $\delta^2$ of $(t-1)^2$ and $(1/\delta-t)^2$. for the strong residues these are $q^2+2(2/\delta-1)q$ with $q=t$ or $q=2d/\delta-t$. for $0\le t\le3$ none decreases as $d$ falls from 0.6. for $3<t\le d/\delta$ all four exceed or equal 4, making the exponential sum at most $3.8e^{-4/1.5}<1$.

at $d=2$, using the sign upstream earns 4 and leaves only $\pm1$. now one bit suffices downstream. random displacements $\pm2$ instead leave four equiprobable optimal settings $\pm1,\pm2$. round a one-bit rival's command to the nearest setting. the conditional entropy of the correct setting given the command is at least one bit. for error probability $p$ it is at most $h_2(p)+p\log_2 3$ by encoding the error indicator and, on error, one of three alternatives. this forces $p>0.18$. each error implies $r\ge(1/2)^2$. **the comparison reverses by more than 0.045.**

even matching the incident energy of $2.96E_0$ in history 1 by plain attenuation at $d=0.6$ gives zero gap. multiplying $S$ by $\sqrt{2.96/5}$ leaves every magnitude above 0.6. the shape of the remainder matters.

## when does the opportunity close?

the clock comes from transit. for example, give a 10 ns pulse a 100 ns optical delay and a 30 ns control latency. these illustrative choices allow the tap to guide a setting and preclude a reaction to the arriving main pulse in time to change it. [sakaguchi et al. (2023)](https://arxiv.org/pdf/2210.17120#page=7), p. 7, report 26.8 ns board latency in a different optical feedforward experiment. a fixed setting observed halfway through a uniform pulse gives half the work. at the pulse end the full table applies and waiting longer recovers nothing. predetermined variation across the pulse cannot beat its mean setting by concavity of $w$. a passive nonlinear response that matched strength on contact could remove the need to anticipate. this receiver has only a preset linear coupler.

## finite optical check

a perfect reading of a finite coherent state would be suspect. i checked the sign of the comparison with two finite taps, ordinary homodyne noise and finite working modes. these are model parameters. take $A=10^4$, tap power fraction $f=10^{-4}$ and reference amplitude $B=300$ in units of $A$. [thekkadath et al. (2021)](https://arxiv.org/pdf/2102.01058#page=1), eq. (1) and fig. 1b, give the homodyne error law and beam-splitter displacement geometry.

a tap measures the pre-tap amplitude with gaussian standard deviation $1/(2A\sqrt f)=0.005$. it transmits amplitude fraction $\sqrt{1-f}$. for transmitted amplitude $y$ the coupler is a lossless rotation with $\sin\theta=u/B$, so $|\sin\theta|\le0.002$. its outputs are

$$
c=\sqrt{1-u^2/B^2},\qquad
(y,B)\longmapsto(cy-u,\ b'=cB+uy/B).
$$

count only $|\mathbb E b'|^2-B^2$ as added coherent work. removing the mean field recovers this increment above the reference. fluctuation energy is excluded. for $|y|\le4$ it is at most $(4d+d^2)^2/B^2$ because $|b'-B|\le(4d+d^2)/B$.

except for a wrong first sign, the two taps and first coupling shift the later amplitude from the ideal by at most $\epsilon=3.6f+3d^2/B^2$. even with a wrong sign, the distinct amplitude labels still determine the original symbol and the first action, so the ideal history's amplitude is a function of the actual arrival. data processing preserves the one-bit bound. using thresholds at zero and, when needed, magnitude 1, the nearest relevant boundary is over 70 standard deviations away. the total contribution of classification errors is below $10^{-10}$.

expanding $y^2-(cy-u)^2$ bounds the error in each needed return by

$$
2d\epsilon+\frac{d^2(16+8d)+(4d+d^2)^2}{B^2}+10^{-10}<0.0007 .
$$

use the sign rule for a lower bound on $L_0$ and the four settings for a lower bound on $H_1$. the ideal full-information and one-bit ceilings, plus the error, bound $H_0$ and $L_1$ from above. even charging this error four times leaves an increase above **0.00645**. run `python3 assignment_02a_check.py` for the rational bounds, work balances, reversal and finite check.

**next decision for jared and astra.** test whether an independently specified source and coupler put substantial probability near this crossing of the actuator limit. a measured crossing would justify a comparison after operating costs. if typical inputs stay on one side, retain this as a restricted possibility. the engineered alphabet and coupling range alone cannot explain recurrence.
