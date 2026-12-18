/* The core ladder: distinct renewable sources, each needing one more unit of
 * memory to tap, with mutation. Individual-based (tau-leaping).
 *
 * Type k (k = 1..K) holds k units of memory and taps sources 1..k.
 *   power per eligible consumer from source j:  p_j = S_j / (1 + (a/rho) * T_j),
 *       T_j = density of all types with k >= j         (fast, renewable source)
 *   birth rate   sum_{j<=k} p_j / (e*k)      (copy energy e per unit of memory)
 *   death rate   d + c/e                     (turnover d, upkeep c per unit)
 *   net growth   sum_{j<=k} (p_j - u) / (e*k),   u = c + e*d  (break-even per unit)
 * Mutation: a birth lands one unit down with probability mu, and D units up
 * with probability mu * jump^(D-1), D = 1..5.
 *
 * After time T, mutation is switched off for T_relax more time units so that types
 * kept alive only by mutation from their neighbours can die out.
 *
 * Output: time series (up to T), then per-type and per-source summaries.
 *
 * Build: gcc -O3 -march=native -o core_ladder core_ladder.c -lm
 * Usage: ./core_ladder supplies.txt T seed [mu] [jump] [V] [T_relax]
 */
#include <math.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>

#define KMAX 256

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
    if (argc < 4) { fprintf(stderr, "usage: supplies.txt T seed [mu] [jump] [V] [T_relax]\n"); return 1; }
    FILE *f = fopen(argv[1], "r");
    if (!f) { perror("supplies"); return 1; }
    static double S[KMAX + 2];
    int K = 0; double val;
    while (K < KMAX && fscanf(f, "%lf", &val) == 1) S[++K] = val;
    fclose(f);
    double T = atof(argv[2]); uint64_t seed = strtoull(argv[3], 0, 10);
    double mu = argc > 4 ? atof(argv[4]) : 1e-3;
    double jump = argc > 5 ? atof(argv[5]) : 0.0;
    double V = argc > 6 ? atof(argv[6]) : 500.0;
    double Trelax = argc > 7 ? atof(argv[7]) : 0.0;
    const double c = 0.5, e = 1.0, d = 0.5, rho = 1.0, a = 1.0, u = c + e * d;
    const double present = 10.0, established = 50.0;
    s[0] = seed * 0x9E3779B97F4A7C15ULL + 1; s[1] = seed ^ 0xD1B54A32D192ED03ULL;
    for (int i = 0; i < 20; i++) next();

    static double H[KMAX + 2], p[KMAX + 2], b[KMAX + 2], dH[KMAX + 8];
    static double first_est[KMAX + 2], last_seen[KMAX + 2];
    for (int k = 0; k <= K + 1; k++) { H[k] = 0; first_est[k] = -1; last_seen[k] = -1; }
    H[1] = floor(V * fmax(rho / a * (S[1] / u - 1.0), 0.02));

    int samples = 400; double tnext = 0, t = 0;
    printf("# K %d  mu %g  jump %g  V %g  u %g\n", K, mu, jump, V, u);
    printf("# t frontier mean median type1_density n_types harvested_power total_density\n");
    int peak = 0;
    while (t < T + Trelax) {
        double mu_now = t < T ? mu : 0.0;
        double tail = 0, maxrate = 1.0, cum = 0;
        for (int j = K; j >= 1; j--) { tail += H[j] / V; p[j] = S[j] / (1.0 + (a / rho) * tail); }
        for (int k = 1; k <= K; k++) {
            cum += p[k]; b[k] = cum / (e * k);
            if (H[k] > 0 && b[k] > maxrate) maxrate = b[k];
        }
        double dt = 0.1 / maxrate; if (dt > 0.05) dt = 0.05;

        if (t >= tnext && t < T) {
            int front = 0, ntypes = 0; double tot = 0, sumk = 0, harvest = 0;
            for (int k = 1; k <= K; k++) {
                if (H[k] >= present) { front = k; ntypes++; }
                tot += H[k]; sumk += k * H[k];
            }
            double tl = 0;
            for (int j = K; j >= 1; j--) { tl += H[j] / V; harvest += p[j] * tl; }
            double acc = 0; int med = 0;
            for (int k = 1; k <= K; k++) { acc += H[k]; if (acc >= 0.5 * tot) { med = k; break; } }
            printf("%.1f %d %.3f %d %.4f %d %.4f %.4f\n", t, front, tot > 0 ? sumk / tot : 0, med,
                   H[1] / V, ntypes, harvest, tot / V);
            tnext += T / samples;
        }
        for (int k = 1; k <= K; k++) {
            if (H[k] >= established && k > peak) peak = k;
            if (H[k] >= established && first_est[k] < 0) first_est[k] = t;
            if (H[k] >= present) last_seen[k] = t;
        }

        for (int k = 0; k <= K + 6; k++) dH[k] = 0;
        for (int k = 1; k <= K; k++) {
            if (H[k] <= 0) continue;
            double births = poisson(H[k] * b[k] * dt), deaths = poisson(H[k] * (d + c / e) * dt);
            if (deaths > H[k]) deaths = H[k];
            double down = poisson(births * mu_now), moved = down, upm[6], pr = mu_now;
            for (int D = 1; D <= 5; D++) { upm[D] = poisson(births * pr); moved += upm[D]; pr *= jump; }
            if (moved > births) { down = 0; moved = 0; for (int D = 1; D <= 5; D++) upm[D] = 0; }
            dH[k] += births - moved - deaths;
            dH[k > 1 ? k - 1 : k] += down;
            for (int D = 1; D <= 5; D++) dH[k + D <= K ? k + D : k] += upm[D];
        }
        for (int k = 1; k <= K; k++) { H[k] += dH[k]; if (H[k] < 0) H[k] = 0; }
        t += dt;
    }
    double tail = 0;
    for (int j = K; j >= 1; j--) { tail += H[j] / V; p[j] = S[j] / (1.0 + (a / rho) * tail); }
    printf("# peak %d\n", peak);
    printf("# types: k density first_established last_seen\n");
    for (int k = 1; k <= K; k++)
        printf("T %d %.4f %.1f %.1f\n", k, H[k] / V, first_est[k], last_seen[k]);
    printf("# sources: j supply realized_power\n");
    for (int j = 1; j <= K; j++) printf("S %d %.5f %.5f\n", j, S[j], p[j]);
    return 0;
}
