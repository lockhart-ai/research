# I002 post hoc fits

Not pre-registered. From `analysis/fit_course.py`.

## Drive effect under D1, pulse count, independent minus twin, relative to twin

| t | measured | pre-registered form (A = 0.36, tau_g = 200, tau_d = 50) |
| --- | --- | --- |
| 0 | +1.5% | -0.0% |
| 50 | -23.6% | -14.8% |
| 100 | -28.0% | -17.0% |
| 150 | -24.3% | -15.2% |
| 200 | -21.4% | -12.6% |
| 250 | -20.7% | -10.1% |
| 300 | -18.2% | -7.9% |
| 350 | -13.7% | -6.2% |
| 400 | -9.9% | -4.9% |
| 450 | -8.9% | -3.8% |
| 500 | -7.3% | -3.0% |
| 550 | -6.9% | -2.3% |
| 600 | -6.1% | -1.8% |

Fit of the pre-registered form: A = 1.06, tau_g = 195, tau_d = 100; r.m.s. residual 3.5 points.
Fit with a lag before regrowth: A = 0.74, tau_g = 240, tau_d = 190, lag = 95; r.m.s. residual 3.0 points.
Residual of the pre-registered parameters: 8.3 points.

Excess of pulses in currently-low regions falls to half by t = 46; deficit in currently-high regions falls to half by t = 326. Mismatch at the fork: 18.1 pulses missing from high regions, 19.0 in excess in low regions, of 57.8 in the twin arm.

Pulses in regions whose feed is high (low) just after the fork, independent minus twin, by frame:

t=0: -18.1 (+19.0); t=10: -18.6 (+19.7); t=20: -18.7 (+20.0); t=30: -18.6 (+20.5); t=40: -18.7 (+15.7); t=50: -18.5 (+4.7); t=60: -18.7 (+3.7); t=70: -18.5 (+2.8); t=80: -18.5 (+2.1); t=100: -17.1 (+1.1); t=150: -14.0 (+0.1); t=200: -12.0 (-0.1); t=250: -11.7 (-0.2); t=300: -10.1 (-0.1); t=350: -7.4 (-0.3); t=400: -5.2 (-0.2); t=450: -4.8 (-0.2); t=500: -3.5 (-0.5); t=550: -3.5 (-0.4); t=600: -2.5 (-0.8)

## Record effect against the radius kept, D1

- n: effect(r) = -1.58% exp(-r / 3.8); values r=0: -1.47%, r=1: -1.36%, r=2: -1.00%, r=4: -0.41%, r=8: -0.16%
- V: effect(r) = -1.24% exp(-r / 10.7); values r=0: -0.97%, r=1: -1.32%, r=2: -1.21%, r=4: -0.87%, r=8: -0.45%
- cons: effect(r) = -1.65% exp(-r / 6.6); values r=0: -1.58%, r=1: -1.51%, r=2: -1.24%, r=4: -0.88%, r=8: -0.46%

## Record effect against the radius kept, D3

- n: effect(r) = +1.92% exp(-r / 1.8); values r=0: +1.89%, r=1: +1.16%, r=2: +0.66%, r=4: +0.08%, r=8: -0.12%
- V: effect(r) = +1.74% exp(-r / 1.1); values r=0: +1.71%, r=1: +0.80%, r=2: +0.31%, r=4: -0.34%, r=8: -0.34%
- cons: effect(r) = +1.35% exp(-r / 1.3); values r=0: +1.30%, r=1: +0.71%, r=2: +0.33%, r=4: -0.32%, r=8: -0.34%

