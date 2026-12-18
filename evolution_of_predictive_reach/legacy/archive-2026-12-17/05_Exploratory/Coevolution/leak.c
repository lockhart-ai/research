/* Coevolution on the priced ladder, individual-based (tau-leaping).
 *
 * Hosts harvest a fixed abiotic signal whose structure is all at depth 1, so
 * alone they need one bit of memory. Parasites harvest hosts. A host with n
 * bits of memory is only predictable from n symbols of context, so a parasite
 * needs depth k >= n to exploit it.
 *
 * Per-capita rates (x, y are densities = counts / V):
 *   host n      birth  A*R*w / (e*n)
 *               death  d + c/e + beta * y_{>=n} / (e*n)
 *   parasite k  birth  gamma*beta * x_{<=k} / (e*k)
 *               death  d + c/e
 *   resource    R = rho / (rho + a * x_total)        (fast resource)
 * Each birth moves to depth +1 or -1 with probability mu each.
 * A trickle of depth-1 parasites immigrates so the race can restart.
 *
 * Build: gcc -O3 -march=native -o coevolve coevolve.c -lm
 * Usage: ./coevolve A parasites(0/1) T seed [V] [w]
 */
#include <math.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>

#define N 120

static uint64_t s[2];
static inline uint64_t rotl(uint64_t x, int k) { return (x << k) | (x >> (64 - k)); }
static inline uint64_t next(void) {
    uint64_t s0 = s[0], s1 = s[1], r = s0 + s1;
    s1 ^= s0; s[0] = rotl(s0, 55) ^ s1 ^ (s1 << 14); s[1] = rotl(s1, 36);
    return r;
}
static inline double unif(void) { return ((next() >> 11) + 0.5) * (1.0 / 9007199254740992.0); }
static double gauss(void) { return sqrt(-2.0 * log(unif())) * cos(6.283185307179586 * unif()); }
static double poisson(double m) {
    if (m <= 0) return 0;
    if (m < 30) {
        double L = exp(-m), p = 1.0; long k = 0;
        do { k++; p *= unif(); } while (p > L);
        return (double)(k - 1);
    }
    double v = floor(m + sqrt(m) * gauss() + 0.5);
    return v < 0 ? 0 : v;
}

int main(int argc, char **argv) {
    if (argc < 5) { fprintf(stderr, "usage: A parasites T seed [V] [w]\n"); return 1; }
    double A = atof(argv[1]); int par = atoi(argv[2]); double T = atof(argv[3]);
    uint64_t seed = strtoull(argv[4], 0, 10);
    double V = argc > 5 ? atof(argv[5]) : 1000.0;
    double w = argc > 6 ? atof(argv[6]) : 0.531;
    const double c = 0.5, e = 1.0, d = 0.5, rho = 1.0, a = 1.0, beta = 1.0, gamma_ = 0.5;
    const double leak = argc > 7 ? atof(argv[7]) : 0;
    const double mu = 1e-3, immig = 1.0;      /* depth-1 parasites per unit time */
    const double present = 10.0;              /* individuals that count as "present" */
    s[0] = seed * 0x9E3779B97F4A7C15ULL + 1; s[1] = seed ^ 0xD1B54A32D192ED03ULL;
    for (int i = 0; i < 20; i++) next();

    static double H[N + 2], P[N + 2], ygeq[N + 3], xleq[N + 2];
    for (int i = 0; i <= N + 1; i++) H[i] = P[i] = 0;
    double u = c + e * d;
    H[1] = floor(V * fmax(rho / a * (A * w / u - 1.0), 1.0));
    P[1] = par ? floor(0.1 * V) : 0;

    int samples = 200; double tnext = 0, t = 0;
    /* running late-time averages (last half) */
    double sum_hf = 0, sum_pf = 0, sum_hm = 0, sum_up = 0, wsum = 0;
    int hf_min = N, hf_max = 0, pf_min = N, pf_max = 0;
    printf("# t host_front par_front host_mean x_total y_total\n");
    while (t < T) {
        double xt = 0; xleq[0] = 0;
        for (int n = 1; n <= N; n++) { xt += H[n]; xleq[n] = xt / V; }
        ygeq[N + 1] = 0;
        for (int n = N; n >= 1; n--) ygeq[n] = ygeq[n + 1] + P[n] / V;
        double R = rho / (rho + a * xt / V);
        double maxrate = 1.0;
        static double bh[N + 2], dh[N + 2], bp[N + 2];
        for (int n = 1; n <= N; n++) {
            bh[n] = A * R * w / (e * n);
            dh[n] = d + c / e + beta * ((1-leak)*ygeq[n]+leak*ygeq[1]) / (e * n);
            bp[n] = gamma_ * beta * ((1-leak)*xleq[n]+leak*xleq[N]) / (e * n);
            if (H[n] > 0) { if (bh[n] > maxrate) maxrate = bh[n]; if (dh[n] > maxrate) maxrate = dh[n]; }
            if (P[n] > 0 && bp[n] > maxrate) maxrate = bp[n];
        }
        double dt = 0.1 / maxrate; if (dt > 0.05) dt = 0.05;

        if (t >= tnext) {
            int hf = 0, pf = 0; double hm = 0, yt = 0, up = 0;
            for (int n = 1; n <= N; n++) {
                if (H[n] >= present) hf = n;
                if (P[n] >= present) pf = n;
                hm += n * H[n]; yt += P[n]; up += u * n * (H[n] + P[n]) / V;
            }
            printf("%.2f %d %d %.3f %.4f %.4f\n", t, hf, pf, xt > 0 ? hm / xt : 0, xt / V, yt / V);
            if (t >= 0.5 * T) {
                sum_hf += hf; sum_pf += pf; sum_hm += xt > 0 ? hm / xt : 0; sum_up += up; wsum += 1;
                if (hf < hf_min) hf_min = hf; if (hf > hf_max) hf_max = hf;
                if (pf < pf_min) pf_min = pf; if (pf > pf_max) pf_max = pf;
            }
            tnext += T / samples;
        }

        static double dH[N + 2], dP[N + 2];
        for (int n = 0; n <= N + 1; n++) dH[n] = dP[n] = 0;
        for (int n = 1; n <= N; n++) {
            if (H[n] > 0) {
                double b = poisson(H[n] * bh[n] * dt), k = poisson(H[n] * dh[n] * dt);
                if (k > H[n]) k = H[n];
                double upm = poisson(b * mu), dn = poisson(b * mu);
                if (upm + dn > b) { upm = 0; dn = 0; }
                dH[n] += b - upm - dn - k;
                dH[n < N ? n + 1 : n] += upm; dH[n > 1 ? n - 1 : n] += dn;
            }
            if (P[n] > 0) {
                double b = poisson(P[n] * bp[n] * dt), k = poisson(P[n] * (d + c / e) * dt);
                if (k > P[n]) k = P[n];
                double upm = poisson(b * mu), dn = poisson(b * mu);
                if (upm + dn > b) { upm = 0; dn = 0; }
                dP[n] += b - upm - dn - k;
                dP[n < N ? n + 1 : n] += upm; dP[n > 1 ? n - 1 : n] += dn;
            }
        }
        if (par) dP[1] += poisson(immig * dt);
        for (int n = 1; n <= N; n++) {
            H[n] += dH[n]; if (H[n] < 0) H[n] = 0;
            P[n] += dP[n]; if (P[n] < 0) P[n] = 0;
        }
        t += dt;
    }
    printf("# late host_front mean %.3f min %d max %d | par_front mean %.3f min %d max %d | host_mean %.3f | upkeep_over_supply %.4f\n",
           sum_hf / wsum, hf_min, hf_max, sum_pf / wsum, pf_min, pf_max, sum_hm / wsum,
           (sum_up / wsum) / (A * w));
    printf("# final hosts:");
    for (int n = 1; n <= N; n++) if (H[n] >= present) printf(" %d:%.0f", n, H[n]);
    printf("\n# final parasites:");
    for (int n = 1; n <= N; n++) if (P[n] >= present) printf(" %d:%.0f", n, P[n]);
    printf("\n");
    return 0;
}
