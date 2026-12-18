/* Coordination under eavesdropping, individual-based (tau-leaping).
 *
 * Fourth pass. The arms race in coevolve.c has a hole: a host that behaves
 * randomly cannot be read at any depth, and noise is free. Here hosts have a
 * reason not to randomise. A host with an n-bit code is readable by partners
 * who hold the same code, and coordinating with them raises its harvest. A
 * parasite with depth k >= n can read the code too and exploits it.
 *
 * Host strategies
 *   solitary   behaves randomly: no coordination income, immune to parasites,
 *              1 bit of memory.
 *   coder n    n bits of memory (n = 1..N).
 *              income  A*R*(ws + wc*q_n),  q_n = r + (1-r)*x_n/x_total
 *              (r = chance the partner is kin holding the same code)
 *              loss    beta * y_{>=n}
 * Parasite k   income  gamma*beta * (density of coders with n <= k)
 * Everyone     copy energy e per bit, upkeep c per bit, turnover d.
 * Resource     R = rho / (rho + a * x_total).
 * Mutation     births move one depth up or down, or between coder and
 *              solitary, each with probability mu. Depth-1 parasites trickle in.
 *
 * Build: gcc -O3 -march=native -o coord coord.c -lm
 * Optional leak: a parasite too shallow to read a code still earns this
 * fraction of the full return from it (and the host loses the same fraction).
 * leak = 0 means codes are perfectly opaque below their own depth.
 *
 * Usage: ./coord A parasites T seed ws wc r [V] [leak]
 */
#include <math.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>

#define N 200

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
    if (argc < 8) { fprintf(stderr, "usage: A parasites T seed ws wc r [V] [leak]\n"); return 1; }
    double A = atof(argv[1]); int par = atoi(argv[2]); double T = atof(argv[3]);
    uint64_t seed = strtoull(argv[4], 0, 10);
    double ws = atof(argv[5]), wc = atof(argv[6]), r = atof(argv[7]);
    double V = argc > 8 ? atof(argv[8]) : 500.0;
    double leak = argc > 9 ? atof(argv[9]) : 0.0;
    const double c = 0.5, e = 1.0, d = 0.5, rho = 1.0, a = 1.0, beta = 1.0, gamma_ = 0.5;
    const double mu = 1e-3, immig = 1.0, present = 10.0;
    const double u = c + e * d;
    s[0] = seed * 0x9E3779B97F4A7C15ULL + 1; s[1] = seed ^ 0xD1B54A32D192ED03ULL;
    for (int i = 0; i < 20; i++) next();

    static double H[N + 2], P[N + 2], ygeq[N + 3], xleq[N + 2];
    static double bh[N + 2], dh[N + 2], bp[N + 2], dH[N + 2], dP[N + 2];
    for (int i = 0; i <= N + 1; i++) H[i] = P[i] = 0;
    H[1] = floor(V * fmax(rho / a * (A * (ws + wc) / u - 1.0), 1.0));   /* coders, depth 1 */
    P[1] = par ? floor(0.1 * V) : 0;

    int samples = 400; double tnext = 0, t = 0;
    double sum_hf = 0, sum_pf = 0, sum_sol = 0, sum_hm = 0, wsum = 0;
    int hf_min = N, hf_max = 0;
    printf("# t coder_front par_front solitary_share coder_mean x_total y_total\n");
    while (t < T) {
        double xt = H[0]; xleq[0] = 0; double xc = 0;
        for (int n = 1; n <= N; n++) { xc += H[n]; xleq[n] = xc / V; }
        xt += xc;
        ygeq[N + 1] = 0;
        for (int n = N; n >= 1; n--) ygeq[n] = ygeq[n + 1] + P[n] / V;
        double R = rho / (rho + a * xt / V);
        double maxrate = 1.0;
        double b0 = A * R * ws / e;                      /* solitary birth, 1 bit */
        if (H[0] > 0 && b0 > maxrate) maxrate = b0;
        for (int n = 1; n <= N; n++) {
            if (H[n] > 0) {
                double q = r + (1.0 - r) * (xt > 0 ? H[n] / xt : 0);
                bh[n] = A * R * (ws + wc * q) / (e * n);
                dh[n] = d + c / e + beta * ((1.0 - leak) * ygeq[n] + leak * ygeq[1]) / (e * n);
                if (bh[n] > maxrate) maxrate = bh[n];
                if (dh[n] > maxrate) maxrate = dh[n];
            }
            if (P[n] > 0) {
                bp[n] = gamma_ * beta * ((1.0 - leak) * xleq[n] + leak * xleq[N]) / (e * n);
                if (bp[n] > maxrate) maxrate = bp[n];
            }
        }
        double dt = 0.1 / maxrate; if (dt > 0.05) dt = 0.05;

        if (t >= tnext) {
            int hf = 0, pf = 0; double hm = 0, yt = 0;
            for (int n = 1; n <= N; n++) {
                if (H[n] >= present) hf = n;
                if (P[n] >= present) pf = n;
                hm += n * H[n]; yt += P[n];
            }
            double sol = xt > 0 ? H[0] / xt : 0;
            printf("%.2f %d %d %.4f %.3f %.4f %.4f\n", t, hf, pf, sol, xc > 0 ? hm / xc : 0, xt / V, yt / V);
            if (t >= 0.5 * T) {
                sum_hf += hf; sum_pf += pf; sum_sol += sol; sum_hm += xc > 0 ? hm / xc : 0; wsum += 1;
                if (hf < hf_min) hf_min = hf; if (hf > hf_max) hf_max = hf;
            }
            tnext += T / samples;
        }

        for (int n = 0; n <= N + 1; n++) dH[n] = dP[n] = 0;
        if (H[0] > 0) {
            double b = poisson(H[0] * b0 * dt), k = poisson(H[0] * (d + c / e) * dt);
            if (k > H[0]) k = H[0];
            double tocoder = poisson(b * mu); if (tocoder > b) tocoder = b;
            dH[0] += b - tocoder - k; dH[1] += tocoder;
        }
        for (int n = 1; n <= N; n++) {
            if (H[n] > 0) {
                double b = poisson(H[n] * bh[n] * dt), k = poisson(H[n] * dh[n] * dt);
                if (k > H[n]) k = H[n];
                double up = poisson(b * mu), dn = poisson(b * mu), so = poisson(b * mu);
                if (up + dn + so > b) { up = dn = so = 0; }
                dH[n] += b - up - dn - so - k;
                dH[n < N ? n + 1 : n] += up; dH[n > 1 ? n - 1 : n] += dn; dH[0] += so;
            }
            if (P[n] > 0) {
                double b = poisson(P[n] * bp[n] * dt), k = poisson(P[n] * (d + c / e) * dt);
                if (k > P[n]) k = P[n];
                double up = poisson(b * mu), dn = poisson(b * mu);
                if (up + dn > b) { up = dn = 0; }
                dP[n] += b - up - dn - k;
                dP[n < N ? n + 1 : n] += up; dP[n > 1 ? n - 1 : n] += dn;
            }
        }
        if (par) dP[1] += poisson(immig * dt);
        for (int n = 0; n <= N; n++) {
            H[n] += dH[n]; if (H[n] < 0) H[n] = 0;
            P[n] += dP[n]; if (P[n] < 0) P[n] = 0;
        }
        t += dt;
    }
    printf("# late coder_front mean %.3f min %d max %d | par_front mean %.3f | solitary_share %.4f | coder_mean %.3f\n",
           sum_hf / wsum, hf_min, hf_max, sum_pf / wsum, sum_sol / wsum, sum_hm / wsum);
    return 0;
}
