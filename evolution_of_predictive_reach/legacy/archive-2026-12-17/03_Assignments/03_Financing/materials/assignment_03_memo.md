# 03 · what a forecast can pay for

*one programmable radio receiver · independent investigation for jared and astra · 17 december 2026*

**keeping the first forecast’s surplus raises the chance of sustaining a better one from 8.43% to 20.84% in this model.** the same receiver tries the same random change for the same twelve pulses in both histories. it has exactly the same chance of trying a better configuration. the extra work can pay to save that configuration and keep it running through early misses.

the most revealing result came one change later. **making changes more affordable can also make a good predictor easier to lose.** in a second comparison with equal trials, keeping the surplus increased the chance of reaching three useful inputs. it reduced the chance of keeping at least two. the circuit can afford to save more bad changes too.

these are calculated probabilities for a supplied machine. its surplus buys a durable change to an existing circuit. the origin of the circuit, its spare inputs and its ability to vary remain outside the explanation.

## one source, one receiver

each packet contains a weak pilot followed by a burst of radio energy. the sender independently chooses one of two equally likely relative phases for each burst. a forecast determines which phase the receiver accepts. the source never changes in response to the receiver.

write the two incoming amplitudes as $(1,iS)/\sqrt{2}$, where $S=\pm1$. the receiver latches a sign $A$ that multiplies the second input. a passive coupler sends amplitudes $-i(1+AS)/2$ and $-(1-AS)/2$ to its outputs. squaring gives the energy fractions

$$
f_3=(1+AS)/2,\qquad f_4=1-f_3.
$$

only port 3 charges the store. port 4 terminates in a load that dissipates its share. the binary return follows from interference. the receiver gets no separate signal evaluating its answer. the signs matter through the flow of energy.

the coupler follows [wang et al., §3.1, eqs. 1–3](https://doi.org/10.3390/mi14051071). their equal split in eqs. 4–5 concerns a different input phase. [shen and clerckx, fig. 4 and eqs. 45–46](https://arxiv.org/pdf/2009.05967#page=7) analyse adjustable phases before one rectifier. i supply the binary source, pilot, switch and timing.

**the physical deadline.** the pilot ends and the sign is locked 40 microseconds before a 10 microsecond burst. at the chosen drive a switch takes about 35 microseconds to close. no response initiated on arrival can complete in time. the model allows one setting and no delay line. [shekhar, vinoy and ananthasuresh, p. 650, table iii](https://doi.org/10.1109/JMEMS.2017.2688519) measured 33–37 microseconds at pull-in voltage and faster switching under stronger drive. these values motivate a timescale. a faster circuit or a second rectifier could change the inference.

## what changes

six pilot samples are available in fixed slots before commitment. each switchable input can add, subtract or ignore its sample. in units of readout noise the samples are

$$
X_j=\mu S+Z_j,\qquad \mu=\Phi^{-1}(0.75).
$$

the $Z_j$ are independent standard normal variables. $\Phi$ denotes their cumulative distribution. the device holds only the sign of the sum of the enabled, signed readings. it discards the analog values by commitment and breaks ties at random. the stored settings and the incoming reserve are independent of the fresh $S$. [zeng and zhang, eqs. 15–16 and 29](https://arxiv.org/pdf/1403.7870#page=5) model noisy pilots and deduct training work in wireless power transfer. their pilots run in the opposite direction. the noise level and independence here are assumptions.

start with one adding input. the other inputs can have unknown wiring polarities. i label them by their effect after accounting for polarity. at each edit a timer triggers a random choice of one input and either of its two other settings, all twelve choices equally likely. a temporary register holds the change. after twelve trial packets the circuit saves the new settings if it can pay for the write and one more packet of service. otherwise it reverts to the old settings. a drop below the operating requirement interrupts service. no other test decides which change to save.

**the observer’s test.** measure how much the sign held at commitment predicts $S$ 40 microseconds ahead. use fresh, equally likely signs for every configuration, including survivors. call an advance sustained if a saved configuration above the original score operates without interruption for the next 200 packets, until the next edit. an interrupted run counts as a failure. i chose the trial and service intervals. the volatile register clears at the trial boundary by design. only the within-packet deadline comes from the switch.

with $a$ adding and $b$ subtracting inputs, normal summation and binary symmetry give

$$
p=\Pr(A=S)=\Phi\!\left(\mu\frac{a-b}{\sqrt{a+b}}\right),
\qquad I(A;S)=1-h_2(p).
$$

use $p=1/2$ with no inputs. $h_2$ is binary entropy in bits. the prediction is still held in one binary setting.

| first change | chance | correct | bits |
| --- | ---: | ---: | ---: |
| remove the input | 1/12 | 0.5000 | 0 |
| reverse it | 1/12 | 0.2500 | 0.18872 |
| add a subtracting input | 5/12 | 0.5000 | 0 |
| add an agreeing input | 5/12 | 0.82993 | 0.34213 |

the original score is 0.18872 bits. reversal preserves that information while using it badly. the **average proposed change is a loss of 0.03044 bits**. none of these scores enters the circuit.

## who pays

use $F$ for the electrical work available from a full hit. take the main packet to carry $2.5F$. a hit contributes $F$ to the charging circuit and loses $1.5F$ in conversion. a miss dumps $2.5F$. the pilot is supplied every time and dissipated separately, including unused samples. no pilot energy is credited to the store. the receiver keeps the proceeds after supplying a fixed external load. it can draw on that reserve to change its own settings.

| item | work in units of $F$ |
| --- | ---: |
| usable starting reserve and capacity | 18 and 40 |
| required load per packet | 0.50 |
| regulation, timing and standby per packet | 0.05 |
| phase control and reset per packet | 0.05 |
| each enabled pilot input per packet | 0.05 |
| one edit, including setup, random draw and voltage check | 1 |
| one durable write of a fixed record | 18.8 |

pay $c_n=0.60+0.05n$ before receiving a packet with $n$ enabled inputs. if the balance $B$ covers this, the new balance is $\min(40,B-c_n+f_3)$. overflow goes to an external load. balances below the required debit end the uninterrupted history. unused subsequent packets still arrive and go to waste. all future edits use the same timer, costs and storage. no reload of the store occurs.

**where the prices come from.** they are design assumptions. for scale, $F=100$ nanojoules would mean a 25 milliwatt incident burst, a 4 microjoule usable store and a 1.88 microjoule write. a capacitor of 1 microfarad between 2.2 and 3.6 volts gives about 4.06 microjoules. [ransford et al., §§2.1 and 2.6, table 2](https://www.usenix.org/legacy/event/hotpower08/tech/full_papers/ransford/ransford_html/) describe voltage-based checkpointing and report 461 nanojoules for one register-to-flash instruction on their prototype. four such operations give a reference scale for a small record with control fields. a compact setting could cost much less. [pletcher et al., §v, table i](https://doi.org/10.1109/JSSC.2008.2007438) measured 52 microwatts in a different radio receiver, about 0.52 nanojoules over ten microseconds.

i assume a regulated store, low-cost analog comparison, sufficient time and peak current between packets for a write, and spare pre-erased memory. the 5 nanojoule input and switch allowances, leakage, checking, reset and write overheads have no measured joint bound here. the starting hardware, memory preparation and source construction are supplied. [maeng and lucia, §§2.1–2.2](https://www.usenix.org/system/files/osdi18-maeng.pdf#page=3) document the distinction between volatile state lost on interruption and persistent memory in harvested-power systems. the random edits and rollback rule are mine.

## a paired history

run the founder for twelve packets before the first edit. it captures $9F$ on average, pays $7.8F$ and adds $1.2F$ net. in the alternative history a shunt sends any balance above the initial $18F$ to a resistor at that instant. shortfalls remain. the mean amount diverted is $1.398F$ because the shunt takes only positive surpluses.

even twelve misses followed by the most expensive first trial need only $7.8+1+8.4=17.2$ units before the save decision. both receivers therefore complete every candidate trial. there is no replication. the same candidate, pulses and noise can be used on each side.

take ten hits for the founder and ten for an agreeing pair. the ordinary balance before saving is $18+10-7.8-1+10-8.4=20.8$. the shunt leaves $18.6$. saving requires $18.8+0.7=19.5$. the first circuit writes and begins service with $2F$. the second reverts. later misses can still defeat the first.

| outcome per original receiver | keep | shunt |
| --- | ---: | ---: |
| try a more informative setting | 41.67% | 41.67% |
| save it | 25.37% | 13.42% |
| sustain it for 200 packets | 20.84% | 8.43% |
| also restore at least the initial reserve | 20.45% | 8.15% |
| complete service with any setting | 91.85% | 94.76% |

for the exact count, let $H$ and $Y$ be independent hit totals for the founder and the agreeing trial. both are binomial with twelve draws, at respective probabilities 0.75 and 0.82992592. saving needs $H+Y\ge18.7$, or at least 19 hits. the shunt replaces $H$ by $\min(H,7.8)$. weight each balance after saving by its probability of surviving the next 200 draws and multiply by the edit chance $5/12$.

the 12.404 percentage point gain divides into **9.026 points** where the write becomes possible and the new circuit lasts, plus **3.379 points** where both could write and only the larger balance withstands the early losses. figures round separately. the extra balance also saves harmful changes. for example, adding a subtracting input gets written on 5.94% of those trials against 0.27% under shunting, yet almost never lasts. reversion would have kept the working predictor.

**does the origin of the work matter?** add an isolated donor capacitor with $4.2F$ in every arm of a separate comparison, the largest possible shunt. dump the original surplus as before, replace exactly that much from the donor at the store and dissipate the donor’s remainder. in the controls dissipate the whole donor charge. ideal matched delivery restores 20.84% exactly because all subsequent state is identical. giving everyone the same mean transfer after shunting, randomized between adjacent 0.05-unit levels, gives 20.62%. the work is fungible. a matched transfer alone could produce the result.

## could a cheaper receiver do it?

hold the later edit and service rules fixed. during the first twelve packets a static sign avoids all pilot and switching charges. its chance of a sustained improvement is 8.12%. scrambling the founder’s action at full cost gives 3.48%. there is a stronger rival. a blind receiver could split power evenly to avoid the risk of missing, or vary its split with the balance.

**a bound for any blind split.** allow any preset passive linear combination into one useful port, with free adjustments and at most the model’s conversion efficiency. the two possible incoming modes are orthogonal. their projections onto any one normalized port have squared magnitudes summing to at most one. conditional on the past, each blind usable return lies in $[0,1]$ with mean at most $1/2$.

let $X$ be the sum of those twelve returns. the trial hits $Y$ retain the same independent distribution given the agreeing edit. even at a founder cost of just $0.55F$ per packet, saving requires $X+Y\ge17.5$. the trial’s tail probability obeys

$$
\Pr(Y\ge17.5-x)\le0.266119\,(x-5)_+,\qquad 0\le x\le12.
$$

here $(z)_+=\max(z,0)$. check the jumps at $5.5,6.5,\ldots,11.5$. the largest ratio occurs at $7.5$. for any increasing convex function, the chord through the endpoints of $[0,1]$ bounds its conditional expectation by the average at the endpoints. applying this backwards to each return bounds $\mathbb E[(X-5)_+]$ by its value under twelve fair independent all-or-nothing returns, 1.28955078125.

thus even **writing** the better setting has probability at most $0.343174$ conditional on trying it, or **14.30%** overall. the informed system sustains it 20.84% of the time. even waiving the blind receiver’s housekeeping cost gives an upper bound of 20.04%. the bound requires the same service load, pilot exclusion, edit distribution and trial protocol. it cannot rule out a different receiver geometry or an unrestricted change of schedule.

## does another advance follow?

the first change leaves the next packet law untouched. the gross advantage of the agreeing pair over the best single sample remains $0.07993F$ per packet in either history. a single gaussian sample is best decoded by its sign. more generally a binary action with success probability $p$ requires at least $1-h_2(p)$ predictive bits, since the action and its error indicator determine the sign. the agreeing pair uses extra prediction to collect work.

that contribution matters after installation too. operate both inputs at full cost but drive the switch from the first alone throughout trial and service. conditional on the agreeing edit, its chance of being saved and powered for 200 packets falls from 50.01% to 20.85%. this comparison tests survival of the same hardware with the extra reading disconnected from action.

**a financial limit.** the expected operating surpluses of one, two and three agreeing inputs are respectively $0.10000F$, $0.12993F$ and $0.12865F$ per packet. the third improves the score to 0.46676 bits while slightly reducing mean surplus. later increments in accuracy shrink because $\Phi(\mu\sqrt n)$ is concave for positive $n$.

even granting both configurations enough working capital for all 212 trial and service packets and crediting all overflow, the second input’s extra expected return is only $6.34F$. setup and saving cost $19.8F$. at these rates the marginal payback takes about 662 packets. leaving the founder untouched completes the first 224 packets with probability 0.99999994. **the receiver can finance a change that fails to repay its extra cost over this interval.**

## the second intervention

follow the ordinary histories that saved two agreeing inputs. just before the last twelve of their 200 service packets, take those still running with at least $18.4F$. this is 96.28% of those running the pair then, or 20.06% of the original histories. selection occurs before the new intervention. the balance covers twelve pair operations, setup and the most expensive trial even with no hits.

keep or shunt only the positive net gain from these last twelve packets, using the balance at their start as the reference. both histories again complete exactly one identical trial. the only further improvement is an agreeing third input, drawn with probability $4/12$. every other edit gives at most the founder’s score.

| second outcome in this group | keep | shunt |
| --- | ---: | ---: |
| save any new setting | 95.38% | 90.49% |
| sustain three agreeing inputs | 32.78% | 31.94% |
| revert to two and sustain them | 4.62% | 9.51% |
| sustain any gain over the founder | 37.40% | 41.45% |

**the loss of protection is larger than the extra chance of advance.** keeping the gain helps three inputs by 0.85 points but removes 4.89 points of successful reversion. an unaffordable change can protect the incumbent.

**change the acceptance rule.** give the same group a meter that counts trial receipts before overflow. require the trial to cover its own operations too. the loss in the last row shrinks from 4.04 points to 0.62. requiring a further $2F$ surplus nearly erases it and changes its sign to a gain of 0.019 points. sustaining three then falls to 18.65% against 18.42%. guarding the old setting makes advance harder. this comparison grants free extra metering.

a separate calculation follows everyone, shunting only at the first edit and carrying the reserve forward. two consecutive sustained improvements occur in 6.63% of ordinary histories and 2.66% of shunted ones. any sustained gain over the founder in the second interval occurs in 37.56% and 39.07%. by interval six those latter probabilities are 2.97% and 2.99%. these totals include differences in survival and later attempts. the paired interventions isolate equal opportunities.

## where the explanation breaks

**time to save.** the strongest objection is that the temporary setting could finance its own write if allowed to run longer. give it 100 more packets before the save decision and 100 fewer after, with the same 224 packets overall. conditional on trying the better setting, uninterrupted success becomes 99.76% against 99.62%. allowing an additional 100 packets in each arm to restore the full 200 after saving gives the same percentages to two decimals. the founder’s surplus matters little. the distinction between temporary and durable operation depends on how long the temporary register is available.

**money already on hand.** at a starting balance of $24F$, the conditional difference falls to 0.25 percentage points. capacity below $19.5F$ blocks this write entirely. a free write makes the difference less than $10^{-9}$ here. removing the required half-unit load also reduces the difference below 0.02 points. unknown overhead matters. reducing useful output per hit by 10% gives conditional success of 10.63% and zero. even twelve trial hits then leave a shunted receiver below the write threshold.

**redundant signals.** with common gaussian noise correlation $\rho$, replace the agreeing pair’s accuracy by $\Phi(\mu\sqrt{2/(1+\rho)})$. its extra net return vanishes at $\rho=0.28454$. with identical noise the circuit can still save two inputs more often, yet acquires zero extra information.

**recover both outputs.** reclaiming fraction $r$ of the missed work scales the gross advantage by $1-r$. the second input ceases to improve mean surplus at $r=0.37442$. at full recovery every proposed pair lasts in both arms. a 41.67% apparent advance survives removal of the predictive advantage, entirely from the proposal rule. this alternative needs another energy path.

no finite trial proves permanence. with the pair unchanged and one useful port, a sufficiently long run of misses empties even a full store. independent repeated packets eventually generate such a run with probability one.

## a test to reuse

fix a candidate and replay the same future packet outcomes. let $B$ and $B_0$ be the ordinary and diverted balances just before saving, $W$ the write cost and $D$ the least post-write reserve that supports the required service. work backwards from a zero terminal requirement. for a packet costing $c$ and returning $g$, replace the next requirement $d$ by $c+\max(0,d-g)$. any requirement above capacity makes that path impossible. a terminal requirement of 18 tests restoration of the seed.

where both trials finish and $B\ge B_0$, the gain in probability of sustaining this new configuration is exactly

$$
\Pr(B_0<W+D\le B).
$$

this identifies the extra measurements needed beyond mean harvest. record the balance at saving, the write debit and the ordered sequence of later draws and receipts. separate blocked writes from failures after payment. if the incumbent already meets the chosen target, also count what is lost by overwriting it.

there is a check against choosing one lucky price. integrated over all nonnegative $W$, the gain equals

$$
\mathbb E\!\left[(B-D)_+-(B_0-D)_+\right]\le\mathbb E[B-B_0].
$$

each paired path contributes just the width of its affordable interval. for the first agreeing edit this area is $1.398F$. averaging equally over prices from $16F$ to $22F$ gives a conditional difference of 21.25 percentage points. the interval probes sensitivity and carries no claim about the frequency of these prices in nature.

**consequence for the programme.** the result supports one route to establishment in §1.3 under supplied variation and storage. it gives a counterexample to inferring durable accumulation from more affordable changes. the opportunity to earn the next increment stays fixed, so the stronger feedback in §3.3 is open. the next discriminating experiment would vary the time to save and whether a poor edit can displace a working one, while matching the actual edits, incident packets and delivered reserve.

## calculation record

run the two commands in this directory with python 3 and numpy. tested with python 3.12.16 and numpy 2.3.5.

```bash
python3 receiver.py
python3 validate.py
```

**receiver.py** propagates probability over balances in units of $0.05F$ and counts of adding and subtracting inputs. these units represent all specified flows exactly. an independent binomial sum over the first two hit counts, followed by backward survival probabilities, agrees within $10^{-11}$. the price integral sums intervals between consecutive balance levels. a continuous write price rounds up to the next tick without changing a success decision.

**validate.py** separately simulates gaussian samples, signed amplitudes, edits, balances and paired interventions in nanojoules. among 400,000 histories, sustained improvement occurred in 20.81% and 8.44%. among 80,168 eligible second comparisons the gain for three inputs was $0.843\pm0.032$ percentage points and the change for retaining any gain was $-4.114\pm0.072$ points. uncertainties are one paired simulation standard error. they exclude uncertainty about the physical assumptions.

**files.** `results.json` and `validation.json` give the checks and principal calculations. `variants.csv` gives all first changes. `histories.csv` includes all paths and, separately, only consecutive agreeing additions. `second_trial.csv` distinguishes the fresh second intervention from the original histories. `timing.csv`, `sensitivity.csv` and `reserve_grid.csv` report probabilities conditional on trying the agreeing pair. in the sensitivity file check the information change and trial completion columns before calling a surviving pair an improvement or a comparison equally funded.
