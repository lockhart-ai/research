"""Reviewer check R4b (I006, Result 5c): what does "keeps 0.704 with carry-over" measure?

The theory note says that at open access among a lead-L crowd a lead-1 consumer "keeps the
fraction 1 - a^(2(L-1)) of its undisturbed value: 0.469", and "with carry-over it keeps more
(0.704 at r0 = 0.6)". check_Q5 divides the measured valued part by the variance of the lead-1
forecast IN THE SAME, DISTURBED run. R4 part A divides by the same consumer's value in the
undisturbed run and finds 0.42. This script prints both normalisations from one pair of runs
(functions taken from R4_two_crowds.py; a = 0.9, L = 4, r0 = 0.6, cv = 0.02).

Run: python3 R4b_carryover_normalisation.py > out_R4b_carryover_normalisation.txt
"""
import numpy as np
src = open(__file__.replace("R4b_carryover_normalisation.py", "R4_two_crowds.py")).read()
exec(src[:src.index('print(f"Ebar')])

a, L, cv = 0.9, 4, 0.02
for r0 in (0.0, 0.6):
    f = make_feed(500_000, a, 7400 + int(10 * r0))
    base = run(f, a, cv, L, 0.0, 0.0, r0)
    o = run(f, a, cv, L, 1 / theta, 0.0, r0)
    v0 = value(base["h1"], base["Y"])[0]; v = value(o["h1"], o["Y"])[0]
    var0, var = base["h1"][5000:].var(), o["h1"][5000:].var()
    print(f"r0 = {r0}: lead-1 consumer at gL = 1/theta:")
    print(f"   value / its own undisturbed value                              = {v / v0:.3f}")
    print(f"   variance of its forecast, disturbed / undisturbed               = {var / var0:.3f}")
    print(f"   value per unit forecast variance, disturbed / undisturbed       = {(v / var) / (v0 / var0):.3f}   (the theorist's 0.467 and 0.704)")
    print(f"   variance of the stock, disturbed / undisturbed                  = {o['U'][5000:].var() / base['U'][5000:].var():.3f}")
print("Reading: with carry-over the crowd's activity lowers the variance of the stock and of every forecast of it.")
print("Per unit of forecast variance the lead-1 consumer keeps 0.70; of the value it had before the crowd forecast, it")
print("keeps 0.42, which is LESS than the 0.47 without carry-over. 'With carry-over it keeps more' holds only in the first sense.")
