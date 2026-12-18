# predictive reach research log

*opened 17 december 2026 · jared lockhart and astra · private working record*

**how does the work a system earns by predicting its surroundings affect what it can learn to predict next?**

## assignment 01

when a cue points to a separate source of fuel, could a system with less predictive information capture just as much work?

- [01a · the model engine](#01a--how-much-of-the-cue-is-needed)
- [01b · the living population](#01b--what-did-the-population-gain)
- [01r · joint review and open question](#01r--what-could-recur)

## assignment 02

can using one forecast make a better one worth more? in two optical models, the advantage grew because the simpler receiver lost more. the capacity to predict stayed fixed.

- [02a · the value of a second bit](#02a--when-does-pulse-strength-matter)
- [02b · the effect of access to a second beam](#02b--who-can-reach-the-second-beam)
- [02r · joint review and decision](#02r--why-did-prediction-stay-fixed)

## questions under review

| area and note | current assessment | next decision |
| --- | --- | --- |
| §§ 1.1–1.2 [01a](#01a--how-much-of-the-cue-is-needed) | some work targets require more information in one stroke. | which targets and deadlines have a physical basis? |
| § 1.3 [01a](#01a--what-makes-the-bound-decisive) | the cost of a full cycle remains open. | what reaches a load after reset and upkeep? |
| § 6.1 [01b](#01b--what-did-the-population-gain) | a cue helps a population spread and grow. | can we bound work for a simpler rival? |
| §§ 3.2–3.3 [01r](#01r--what-could-recur) · [02r](#02r--why-did-prediction-stay-fixed) | using a forecast can increase the value of precision under constraints. | can the earnings help a successor acquire it? |

## how we judge a claim of necessity

one feasible rival that reaches the target can defeat the claim. necessity requires an informed strategy that succeeds and a bound that rules out every simpler rival under the same constraints.

**where we go next**

[assignment 03](https://chatgpt.com/library?file_id=libfile_fde3_f-b928b7b379b48191a0b5176c2eb0358e_b74174a332f481918b99b71171c94189&account_id=personal) · can a predictor help pay for its own improvement?  · [research assignment guide](https://chatgpt.com/library?file_id=libfile_fde3_f-6c8e99a1dbf48191865635f2e008f074_b74174a332f481918b99b71171c94189&account_id=personal)

[research programme](https://chatgpt.com/library?file_id=libfile_fde3_f-c3da0d0aaca481919f241c0fcc9055ec_b74174a332f481918b99b71171c94189&account_id=personal) · version 5, 17 december 2026  · [research companion](https://chatgpt.com/library?file_id=libfile_fde3_f-0b931cb59df08191b6e111bc1dd9d6f4_b74174a332f481918b99b71171c94189&account_id=personal) · version 1

---

## 01a · how much of the cue is needed?

*17 december 2026 · §§ 1.1–1.3 · [original memo · pdf](https://chatgpt.com/library?file_id=libfile_fde3_f-57a9c8821e248191aa960f068039416c_b74174a332f481918b99b71171c94189&account_id=personal) · [checks and timing](#01a--what-makes-the-bound-decisive)*

**review verdict.** the direction alone beats the published noisy rule after calibration. the full predictive content of the reading is necessary to attain this sensor’s best possible mean work. both conclusions hold within the specified model.

### the comparison

a particle propels itself left or right and supplies the work. one noisy reading of its direction guides a controller that commits to a single motion of a springlike trap.

both use the same stationary start, sensor, trap and deadline of $10\tau$, where $\tau$ is the persistence time. the endpoint is free. no later observations are allowed. we count information retained at commitment about the future propulsion path, which reveals the initial sign in its first instant.

| record and use | bits per decision | work in units of $E_0$ |
| --- | --- | --- |
| no forecast, hold still | 0 | 0 |
| full reading, used directly | 0.912822 | 0.177083 |
| minimum to match that target | 0.645421 | 0.177083 |
| direction alone, calibrated | 0.843385 | 0.215114 |
| full reading, calibrated | 0.912822 | 0.219915 |

*model expectations per stroke. $E_0=\gamma\omega^2\tau$, with drag $\gamma$ and propulsion speed $\omega$. work credits energy received by the trap and debits energy it supplies. device overheads remain unpriced.*

### what the comparison resolves

the raw rule treats a larger reading as evidence of a stronger push. the force has fixed magnitude. a reading farther from zero makes the direction more certain. calibrating the direction alone earns **21.5% more** than the raw rule and **97.8% of the optimum**. a fully informed controller can adopt either rule.

the gain over a blind controller is access to work. the gain over the raw rule can come from reducing losses. even at equal mean input, a direction strategy beats that rule by 20.3%.

even a tiny positive budget can earn some expected work. the minimum depends on the target.

**where the result comes from**

[garcia-millan et al. (2025)](https://doi.org/10.1103/fbgp-qpvv) · eqs. 11–12 and fig. 3c  · [schüttler et al. (2025)](https://doi.org/10.1103/4q4f-1dpx) · eqs. 47, 78–81 and b1

the papers supply the engine and noisy rule. the student derived the information thresholds and rival policies in [memo 01a, pp. 3–8](https://chatgpt.com/library?file_id=libfile_fde3_f-57a9c8821e248191aa960f068039416c_b74174a332f481918b99b71171c94189&account_id=personal).

[back to the question index](#predictive-reach-research-log)

---

## 01a · what makes the bound decisive?

*17 december 2026 · §§ 1.1–1.3 · [return to the result](#01a--how-much-of-the-cue-is-needed)*

### a bound and a strategy that attains it

let $m$ be the mean initial direction given the retained record. completing the square in the work integral gives an attainable optimum of $K\,\mathbb{E}[m^2]$ in units of $E_0$, where $K=1/9+(1-e^{-20})/8$. an appropriate motion and endpoint make both loss terms vanish.

for a fair initial direction, put $g(x)=1-h_2((1-x)/2)$, with $h_2$ the binary entropy in bits. convexity in $x^2$ gives $I=\mathbb{E}[g(m)]\geq g(\sqrt{\mathbb{E}[m^2]})$. a randomized direction label attains equality up to the direction budget. the raw target therefore needs $g(\sqrt{0.75})=0.645421$ bits. at the full optimum any loss of the posterior mean reduces work.

### waiting can change the answer

hold the original target and deadline fixed. both controllers may redesign their motion after the same imposed delay. neither can take another reading.

*the direction budget reaches the target through $0.39555\tau$. the full record reaches it through $0.42105\tau$. values are rounded. both use the same deadline.*

at $0.40\tau$ the direction budget earns at most 0.176415. the full record earns 0.180352. reaching 0.177083 now takes **0.850229 bits** about the original future. lowering the target to the delayed raw rule restores the direction strategy’s advantage.

### what would change the verdict?

both controllers initially see the same sample, so a smaller retained record need not save sensing costs. requiring the trap to return to its origin makes this target unreachable even with exact direction. a physical claim needs the actual delay, reset conditions and net output across cycles.

**review check**

[01a, pp. 4–8](https://chatgpt.com/library?file_id=libfile_fde3_f-57a9c8821e248191aa960f068039416c_b74174a332f481918b99b71171c94189&account_id=personal) · eqs. 2, 4 and 6, appendices a and b. independent calculation reproduced the table, delay crossings and delayed minimum. the narrow delay interval is an analytical sensitivity test. no apparatus delay was measured.

[calculation record for 01a](#calculation-record-for-01a) · [back to the question index](#predictive-reach-research-log)

---

## 01b · what did the population gain?

*17 december 2026 · §§ 1.2, 3.2 and 6.1 · [original memo · markdown](https://chatgpt.com/library?file_id=libfile_fde3_f-57b91eaebd0c81918a7f22499663c593_b74174a332f481918b99b71171c94189&account_id=personal)*

**submitted verdict.** gradient sensing is required for the guided rate of work capture. with unlimited time, waiting defeats the requirement for total work.

**review verdict.** the tested populations gained an expansion advantage from the cue. how much prediction is necessary for either power or total work remains open.

### what was observed

in cremer and colleagues’ study of e. coli, glycerol supplied most of the fuel. by taking up a small amount of aspartate, the population generated a gradient that guided expansion before local starvation. guided populations spread faster and grew larger during the observation period.

| evidence | front speed | interpretation |
| --- | --- | --- |
| guided front | about 3.2 mm/h | observed in the primary study |
| unguided controls | about 0.9 mm/h | memo’s approximate figure readings |
| separate baseline | 0.62 mm/h | 0.594 mm/h predicted by $2\sqrt{D\lambda}$ |
| proposed ceiling | 1.78 mm/h | extrapolation from motion in liquid |

the student estimates a fivefold population difference at 15 hours from figure 4c. removing the cue or disabling the relevant receptor removes the observed gain. neither control establishes a zero-information baseline.

### why the verdict changes

**which rival?** using diffusivity $D$ and growth rate $\lambda$ reproduces one baseline. the memo assumes every rival without gradient sensing reduces to that model and treats a measured diffusivity as its upper limit. neither step is established. even excluding all blind rivals would leave partially informed ones.

**which return?** front speed and population at a deadline measure different things. the study did not measure captured work. even if waiting eventually equalized fuel consumption, different conversion losses and upkeep could leave different amounts of useful work.

**which information?** the estimate of 0.004 bits per second transfers a shallow-gradient bound to a different regime. sensory bits per second and predictive bits retained at a decision are distinct quantities. the claimed 2.4-fold margin remains unverified here.

**evidence and limits**

[cremer et al. (2019)](https://doi.org/10.1038/s41586-019-1733-y) · figs. 2, 4c and extended data 1, 5  · [mattingly et al. (2021)](https://doi.org/10.1038/s41567-021-01380-3) · eq. 1 and discussion

[01b, decisive calculation and appendix](https://chatgpt.com/library?file_id=libfile_fde3_f-57b91eaebd0c81918a7f22499663c593_b74174a332f481918b99b71171c94189&account_id=personal) · the no-cue baseline used different nutrient conditions. the power estimates depend on assumed conversion factors.

[back to the question index](#predictive-reach-research-log)

---

## 01r · what could recur?

*17 december 2026 · §§ 3.2–3.3 and 6.1–6.4 · [01a](#01a--how-much-of-the-cue-is-needed) and [01b](#01b--what-did-the-population-gain)*

**the first investigation asks how much information an existing controller needs. the second shows how a population’s own activity can create a signal worth using.** neither explains how the ability to read a signal first arose.

### where could a new cue come from?

in 01b the cells already have the capacity to follow a chemical gradient. the spatial pattern develops through their activity. it marks where the population has been and can guide movement toward unoccupied territory. fuel can still remain behind the front.

one interpretation is that some of the population’s useful memory resides in its altered surroundings. how much this trace predicts about future returns, beyond what the cells already know, has yet to be established. its creation supplies no additional energy to the community.

### when does timing turn into access?

in 01a a delay erodes the useful correlation. in 01b the observer chooses when to count the population. an earlier arrival could change the eventual work captured if the opportunity disappears or a rival takes it first. [liu et al. (2019)](https://pubmed.ncbi.nlm.nih.gov/31695198/) found that the competitively favoured expansion speed depended on habitat size. speed alone cannot settle the question.

### the distinction to carry forward

as long as supply lasts, a population could keep renewing a cue with the same ability to read it. an increase in predictive capability requires a further explanation.

**when does exploiting a source change the environment so that a system able to predict more gains a larger advantage over the best simpler system?**

compare that difference in return before and after the change. if both systems gain equally, the cue can sustain the existing capability. if the difference grows, we have a candidate for one link in the sequence. we would still need to trace who could pay for the transition and why the effect might repeat.

**open at the close of assignment 01**

for the next review, distinguish a physically imposed deadline from an observation cutoff. the second memo proposes comparing fuel shares under competition. this could establish priority over one rival. the work balance and best simpler rival would still need checking. neither investigation demonstrates self-financing or a rising predictive frontier.

[back to the question index](#predictive-reach-research-log)

---

## 02a · when does pulse strength matter?

*17 december 2026 · §§ 1.1–1.3 and 3.2 · [original memo](https://chatgpt.com/library?file_id=libfile_fde3_f-522f367a3cc081919f71aacf5f09d402_b74174a332f481918b99b71171c94189&account_id=personal) · [calculation](https://chatgpt.com/library?file_id=libfile_fde3_f-ab3fde8661008191bf208ceec76e1ee6_b74174a332f481918b99b71171c94189&account_id=personal) · [joint review](#02r--why-did-prediction-stay-fixed)*

**after the first receiver takes work from a pulse, the next receiver benefits from knowing how strong the pulse is.** before extraction, knowing its phase was enough. the result depends on the size of the adjustment each receiver can make.

### what did the first receiver change?

one bit can distinguish two phases of the field. a second bit can distinguish a weak pulse from a strong one. each receiver samples a pulse in advance and must set its equipment before the main pulse arrives. the forecast concerns light already in flight.

pulses start with strength 1 or 3, equally often. the first receiver reduces the amplitude by 0.6, the largest shift its equipment allows. some pulses now arrive with strength 0.4. the second receiver can avoid overshooting by using a smaller shift on those pulses. the fraction of such pulses rises from one quarter under random shifts to one half under informed shifts.

### what was a second bit worth?

| first action | one bit | two bits | extra work |
| --- | ---: | ---: | ---: |
| idle | 2.0400 | 2.0400 | 0 |
| random sign | 2.0400–2.0404 | 2.0500 | 0.0096–0.0100 |
| informed sign | 1.3200–1.3208 | 1.3400 | 0.0192–0.0200 |

*best gross work at the second receiver per pulse in units of $E_0$. intervals bound the optimum and are rounded outwards. the one-bit bound covers randomized use of the record.*

how much can the second bit add? for a pulse of strength 0.4, matching its strength earns 0.16 units. the full shift earns 0.12. even allowing a one-bit strategy to trade phase accuracy for knowledge of strength, the extra return rises by **at least 0.00925** against random shifts, using unrounded bounds. the two-bit return itself falls by 0.71.

the source delivers 5 units. the first receiver earns 2.04 when informed and spends 0.36 under random shifts. with two bits downstream, the two receivers together net 3.38 and 1.69 respectively before device costs. the first keeps its earnings.

### how fragile is the result?

with a maximum shift of 0.5 or less at both receivers, phase alone suffices. at a limit of 2, informed extraction leaves only one strength. the comparison reverses.

**scope and checks**

[review, pp. 2–7](https://chatgpt.com/library?file_id=libfile_fde3_f-72b29c8d99608191a779376b2f57681c_b74174a332f481918b99b71171c94189&account_id=personal) · the student adapted the proposal of [opatrný, misra and kurizki (2021)](https://doi.org/10.1103/PhysRevLett.127.040602), figs. 1–2. the two receivers and these inputs are modelling choices. rerunning the script and separately bounding the one-bit loss reproduced the direction of the result.

[back to the question index](#predictive-reach-research-log)

---

## 02b · who can reach the second beam?

*17 december 2026 · §§ 1.1–1.3 and 3.2 · [original memo](https://chatgpt.com/library?file_id=libfile_fde3_f-54d438a847f881919eefe8168cf8fd8f_b74174a332f481918b99b71171c94189&account_id=personal) · [calculation](https://chatgpt.com/library?file_id=libfile_fde3_f-6d3ecc1ce92481919ca57130068ae3cb_b74174a332f481918b99b71171c94189&account_id=personal) · [joint review](#02r--why-did-prediction-stay-fixed)*

**the benefit of extra precision depends on which parts of the environment the receiver can reach.** making more light available to both rivals can reverse the result.

### what changed in the light?

a pulse travels along two paths that recombine into two output beams. the first device collects work from the weaker path. at one output, a dim pattern grows brighter as the two paths cancel less completely. the bright pattern loses more energy than the dim one gains. it now pays to estimate both patterns with greater precision.

| first action | two bits | four bits | extra work |
| --- | ---: | ---: | ---: |
| idle | 1.2000 | 1.6000 | 0.4000 |
| random command | 1.2383 | 1.6692 | 0.4308 |
| forecast used | 0.9986 | 1.4493 | 0.4507 |

*best gross work per pulse at one output in units of $E$. the first device earns $2E/9$ when informed and spends $2E/9$ under matched random commands. the reservoirs remain separate.*

against random commands, the return to two more bits rises by **4.61%**. both later returns fall. the extra bits refine the same forecast.

### how much of the other beam is available?

*at 25% access, the extra return is 0.5724 after the forecast and 0.5918 after random commands. the effect reverses at 12.2% against random commands and at 19.1% against idle.*

### could something simpler do this?

at one output a passive attenuator and a fixed phase delay reproduce the same distribution of light while discarding energy. seeing the downstream advantage alone cannot tell us whether a predictor earned work upstream.

**scope and checks**

[review, pp. 8–13](https://chatgpt.com/library?file_id=libfile_fde3_f-72b29c8d99608191a779376b2f57681c_b74174a332f481918b99b71171c94189&account_id=personal) · this second adaptation of the [same optical proposal](https://doi.org/10.1103/PhysRevLett.127.040602) assumes a 90 to 10 split and aligned paths. a separate optimization confirmed the returns and crossings. operating costs and the reason for restricted access remain open.

[back to the question index](#predictive-reach-research-log)

---

## 02r · why did prediction stay fixed?

*17 december 2026 · §§ 1.3, 3.2–3.3 and 6.4 · [brief](https://chatgpt.com/library?file_id=libfile_fde3_f-965ebeca72088191bdad2473a529c7d7_b74174a332f481918b99b71171c94189&account_id=personal) · [both memos and initial review](https://chatgpt.com/library?file_id=libfile_fde3_f-72b29c8d99608191a779376b2f57681c_b74174a332f481918b99b71171c94189&account_id=personal)*

**a system can change the value of a better forecast without changing what any system is able to predict.** that distinction is the main result we take forward.

### what the comparison establishes

in [01r](#01r--what-could-recur) we asked whether using one forecast could increase the benefit of a further distinction. we compared the best returns to a lower and a higher information budget after each of two histories. in one, a device used a forecast. in the other, it made equally frequent adjustments of the same sizes without using the forecast.

in [02a](#02a--when-does-pulse-strength-matter) and [02b](#02b--who-can-reach-the-second-beam) the gap widened because the less informed receiver lost more. the gap also widened relative to leaving the first receiver idle in the main settings. the models give a physical example of the incentive to avoid a loss. neither demonstrates a new source of work for the later receiver.

a fixed extra cost between the two gaps could make precision worth paying for only after the earlier success. neither study priced construction or upkeep. each device kept its own earnings, so the first could never pay for building the second.

### what the original brief left out

the initial review asked whether the better receiver could earn more in absolute terms. even a positive answer would leave the central problem intact. send another million pulses and the same devices face the same decisions. no part of the system can acquire, inherit or lose a capability.

we therefore keep the four returns as a way to diagnose an incentive within a longer history. both investigations drew on the same optical proposal. they count as two calculations in one family, with no experimental test of the proposed comparison.

### what would count as progress?

**does a simple predictor’s success help a more informative successor arise and persist?** trace the proceeds, compare what happens when they cannot fund a change, and measure prediction outside the rules that determine persistence. distinguish a sustained improvement in a lineage from more copies or more opportunities to vary.

**decision after review**

[assignment 03](https://chatgpt.com/library?file_id=libfile_fde3_f-b928b7b379b48191a0b5176c2eb0358e_b74174a332f481918b99b71171c94189&account_id=personal) · one independent investigation of acquisition and persistence. the [assignment guide](https://chatgpt.com/library?file_id=libfile_fde3_f-6c8e99a1dbf48191865635f2e008f074_b74174a332f481918b99b71171c94189&account_id=personal) records how we choose a question, divide responsibilities and handle a negative result. the research programme remains the statement of hypotheses.

[back to the question index](#predictive-reach-research-log)

---

## calculation record for 01a

*17 december 2026 · review check 1 · [original result](#01a--how-much-of-the-cue-is-needed) · [timing](#01a--what-makes-the-bound-decisive)*

the review used equal prior directions, unit direction magnitude, gaussian reading noise of standard deviation 0.5, trap relaxation rate times persistence time of 2, zero thermal diffusion and a deadline of ten persistence times. the output is the mean signed work exported at the trap, before device costs. the instantaneous sensor reads the same cue even when only its direction is retained.

the short check below reproduces the immediate work targets, direction and full-record information, delayed returns and crossings in the review. save the block as a python file and run with python 3. it uses only the standard library and fixed quadrature, with no random draws. the delayed information minimum is checked separately below.

```python
# assignment 01a, check 1 · python 3 · standard library · deterministic
from math import exp, erf, log2, sqrt, tanh, pi
def g(x):
    p = (1 - x) / 2
    return 1 if not p else 1 + p*log2(p) + (1-p)*log2(1-p)
def k(d):
    return (exp(-d) - 2*exp(-2*d)/3)**2 + (exp(-2*d)-exp(-20))/8
def crossing(q):
    lo, hi = 0.0, 1.0
    for _ in range(60):
        d = (lo+hi)/2
        if k(d)*q > target: lo = d
        else: hi = d
    return (lo+hi)/2
def mean(f):
    # even posterior functions, conditional on true direction +1
    return sum(exp(-0.5*(i/1000)**2)*f(abs(tanh(4+2*i/1000)))
               for i in range(-10000,10001))/(1000*sqrt(2*pi))
r = erf(sqrt(2))
target = 0.75*k(0)
q = mean(lambda x: x*x)
print("target, minimum bits", target, g(sqrt(0.75)))
for role, info, m2 in [("direction", g(r), r*r), ("full", mean(g), q)]:
    print(role, "bits, output, delayed output, crossing",
          info, k(0)*m2, k(0.4)*m2, crossing(m2))
print("share of optimum", r*r/q)
```

**delayed minimum.** in the notation of memo 01a, appendix b, the required second moment at a delay of $0.40\tau$ is $q_* = 0.17708333314/K_{0.40} = 0.914523254$. with posterior $P=\tanh(4Y)$, keep $P$ for $|P|<c$ and use the conditional mean in either tail. solving for the cutoff at which the retained posterior has second moment $q_*$ gives $c=0.07557063$ and tail magnitude $0.95826508$. integrating $g$ over that record gives $0.85022944$ bits. this check verifies feasibility and the numerical value. minimality uses the supporting tangent argument in eq. b1 of the memo.

**what changes with the budget.** the 0.645421-bit threshold lets both controllers draw up to the original mean mechanical input. forcing them to draw exactly the same mean input changes the minimum to 0.693559 bits in the memo’s appendix a. counting the entire transient sensor reading would also change what qualifies as a smaller record. none of these calculations prices memory construction, sensing or cyclic reset.

[back to the question index](#predictive-reach-research-log)
