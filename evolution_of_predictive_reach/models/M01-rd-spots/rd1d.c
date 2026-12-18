/*
 * M01-rd-spots: one-dimensional Gray-Scott-type reaction-diffusion system
 * with a feed rate that varies in space and time.
 *
 *   du/dt = Du u_xx - u v^2 + F(x,t) (1 - u) + sigma_u xi_u
 *   dv/dt = Dv v_xx + u v^2 - kappa v        + sigma_v v xi_v
 *
 * Periodic domain of N cells of width dx. Nothing in this file identifies,
 * names, tracks or rewards a subsystem, and nothing refers to prediction.
 * The program only integrates the fields and writes them out; all
 * observation is done afterwards on the written frames.
 *
 * Drives (the feed F(x,t), two levels F_lo and F_hi):
 *   0  constant feed, F = (F_lo + F_hi)/2 everywhere
 *   1  local switching: the domain is cut into regions of Lr cells; every
 *      t_switch each region keeps its level with probability p_stay and
 *      otherwise flips (two-state symmetric Markov chain per region).
 *      p_stay = 0.5 gives the unstructured drive (D3): level redrawn
 *      independently at each switch.
 *   2  travelling pattern: F(x,t) = g(floor((x - c t)/(Lr dx))), g an i.i.d.
 *      fair binary sequence, c = Lr dx / t_switch, so that the feed seen at a
 *      fixed point has the same statistics as the unstructured drive.
 *
 * Time stepping: reaction, feed, noise and V diffusion explicit Euler
 * (Euler-Maruyama); U diffusion backward Euler (periodic tridiagonal solve).
 *
 * Build:  gcc -O3 -march=native -o rd1d rd1d.c -lm
 * Run:    ./rd1d key=value ...   (see usage() and SPEC.md)
 */
#include <math.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

typedef struct { uint64_t s[4]; int have; double spare; } rng_t;

static uint64_t splitmix64(uint64_t *x) {
    uint64_t z = (*x += 0x9E3779B97F4A7C15ULL);
    z = (z ^ (z >> 30)) * 0xBF58476D1CE4E5B9ULL;
    z = (z ^ (z >> 27)) * 0x94D049BB133111EBULL;
    return z ^ (z >> 31);
}
static void rng_seed(rng_t *r, uint64_t seed) {
    uint64_t x = seed;
    for (int i = 0; i < 4; i++) r->s[i] = splitmix64(&x);
    r->have = 0; r->spare = 0.0;
}
static inline uint64_t rotl(uint64_t x, int k) { return (x << k) | (x >> (64 - k)); }
static inline uint64_t rng_next(rng_t *r) { /* xoshiro256** */
    uint64_t *s = r->s, result = rotl(s[1] * 5, 7) * 9, t = s[1] << 17;
    s[2] ^= s[0]; s[3] ^= s[1]; s[1] ^= s[2]; s[0] ^= s[3]; s[2] ^= t; s[3] = rotl(s[3], 45);
    return result;
}
static inline double rng_unif(rng_t *r) { return ((rng_next(r) >> 11) + 0.5) * (1.0 / 9007199254740992.0); }
static inline double rng_normal(rng_t *r) {
    if (r->have) { r->have = 0; return r->spare; }
    double u1 = rng_unif(r), u2 = rng_unif(r);
    double m = sqrt(-2.0 * log(u1)), a = 6.283185307179586 * u2;
    r->spare = m * sin(a); r->have = 1;
    return m * cos(a);
}

/* parameters */
static int    N = 2000, drive = 0, Lr = 100, n_init = 4, noV = 0, dump = 1;
static double dx = 0.1, dt = 0.05, Du = 1.0, Dv = 0.01, kappa = 0.09;
static double F_lo = 0.02, F_hi = 0.04, t_switch = 100.0, p_stay = 0.9;
static double sigma_u = 0.0, sigma_v = 0.0, T = 1000.0, t_burn = 0.0, t_out = 5.0;
static double u0 = 1.0, v_amp = 0.5, u_dip = 0.5; /* initial condition; defaults used in all science runs */
static uint64_t seed = 1, seed_drive = 1;
static char out[1024] = "run";

static void usage(void) {
    fprintf(stderr,
      "rd1d key=value ...\n"
      " N dx dt Du Dv kappa F_lo F_hi drive(0|1|2) Lr(cells) t_switch p_stay\n"
      " sigma_u sigma_v T t_burn t_out seed seed_drive n_init noV(0|1) dump(0|1) out\n"
      " u0 v_amp u_dip (initial condition, for tests)\n");
}
static int parse(int argc, char **argv) {
    for (int i = 1; i < argc; i++) {
        char *eq = strchr(argv[i], '=');
        if (!eq) { usage(); return 1; }
        *eq = 0; const char *k = argv[i], *v = eq + 1;
#define D(name) else if (!strcmp(k, #name)) name = atof(v)
#define I(name) else if (!strcmp(k, #name)) name = atoi(v)
        if (!strcmp(k, "out")) { strncpy(out, v, sizeof(out) - 1); }
        else if (!strcmp(k, "seed")) seed = strtoull(v, 0, 10);
        else if (!strcmp(k, "seed_drive")) seed_drive = strtoull(v, 0, 10);
        I(N); I(drive); I(Lr); I(n_init); I(noV); I(dump);
        D(dx); D(dt); D(Du); D(Dv); D(kappa); D(F_lo); D(F_hi); D(t_switch); D(p_stay);
        D(sigma_u); D(sigma_v); D(T); D(t_burn); D(t_out); D(u0); D(v_amp); D(u_dip);
        else { fprintf(stderr, "unknown key %s\n", k); usage(); return 1; }
        *eq = '=';
    }
    return 0;
}

int main(int argc, char **argv) {
    if (parse(argc, argv)) return 1;
    if (N % Lr) { fprintf(stderr, "N must be a multiple of Lr\n"); return 1; }
    const int nreg = N / Lr;
    const long nsteps = (long)floor(T / dt + 0.5);
    const long sw_steps = (long)floor(t_switch / dt + 0.5);
    const long out_steps = (long)floor(t_out / dt + 0.5);
    const long burn_steps = (long)floor(t_burn / dt + 0.5);
    if (sw_steps < 1 || out_steps < 1) { fprintf(stderr, "bad t_switch or t_out\n"); return 1; }
    const double F_mid = 0.5 * (F_lo + F_hi);
    const double Lr_len = Lr * dx, c = Lr_len / t_switch;
    const double av = Dv * dt / (dx * dx), au = Du * dt / (dx * dx);
    if (av > 0.5) { fprintf(stderr, "explicit V diffusion unstable: Dv dt/dx^2 = %g\n", av); return 1; }

    rng_t rn, rd; rng_seed(&rn, seed * 2654435761ULL + 12345ULL); rng_seed(&rd, seed_drive * 40503ULL + 999ULL);

    double *u = malloc(sizeof(double) * N), *v = malloc(sizeof(double) * N);
    double *vn = malloc(sizeof(double) * N), *F = malloc(sizeof(double) * N);
    double *cp = malloc(sizeof(double) * N), *zz = malloc(sizeof(double) * N), *yy = malloc(sizeof(double) * N);
    float *buf = malloc(sizeof(float) * 2 * N);
    signed char *state = malloc(nreg);

    /* drive bookkeeping */
    const long n_int = nsteps / sw_steps + 2;
    signed char *g = NULL; long g_min = 0, g_len = 0;
    char fn[1100];
    FILE *fdrv = NULL;
    snprintf(fn, sizeof fn, "%s.drive", out);
    fdrv = fopen(fn, "wb");
    if (!fdrv) { perror(fn); return 1; }
    if (drive == 2) {
        g_min = (long)floor((0.0 - c * (T + dt)) / Lr_len) - 2;
        g_len = nreg - g_min + 2;
        g = malloc(g_len);
        for (long i = 0; i < g_len; i++) g[i] = rng_unif(&rd) < 0.5 ? 0 : 1;
        fwrite(g, 1, g_len, fdrv);
    } else {
        for (int r = 0; r < nreg; r++) state[r] = rng_unif(&rd) < 0.5 ? 0 : 1;
    }

    /* initial condition: u = u0, v = 0, plus n_init localised perturbations
       (a dip in u and, unless noV, a bump in v). Passive runs use n_init=0. */
    for (int i = 0; i < N; i++) { u[i] = u0; v[i] = 0.0; }
    for (int j = 0; j < n_init; j++) {
        double x0 = (j + 0.5) * N * dx / n_init;
        for (int i = 0; i < N; i++) {
            double d = fabs((i + 0.5) * dx - x0); if (d > 0.5 * N * dx) d = N * dx - d;
            double b = exp(-d * d / (2 * 0.5 * 0.5));
            if (!noV) v[i] += v_amp * b;
            u[i] -= u_dip * b;
        }
    }

    /* periodic tridiagonal for (1+2a) x_i - a x_{i-1} - a x_{i+1} = b_i, Sherman-Morrison */
    const double bb = 1.0 + 2.0 * au, gam = -bb;
    /* modified diagonal: d0 = bb - gam, dN-1 = bb - a*a/gam, off-diagonals -a */
    double *dd = malloc(sizeof(double) * N);
    for (int i = 0; i < N; i++) dd[i] = bb;
    dd[0] = bb - gam; dd[N - 1] = bb - au * au / gam;
    /* Thomas factors */
    double *mm = malloc(sizeof(double) * N);
    cp[0] = -au / dd[0];
    for (int i = 1; i < N; i++) { mm[i] = dd[i] + au * cp[i - 1]; cp[i] = -au / mm[i]; }
    mm[0] = dd[0];
    /* solve A' z = w with w = (gam,0,...,0,-a) */
    {
        zz[0] = gam / mm[0];
        for (int i = 1; i < N; i++) { double rhs = (i == N - 1 ? -au : 0.0); zz[i] = (rhs + au * zz[i - 1]) / mm[i]; }
        for (int i = N - 2; i >= 0; i--) zz[i] -= cp[i] * zz[i + 1];
    }
    const double zden = 1.0 + zz[0] - au * zz[N - 1] / gam;

    FILE *ff = NULL, *fts = NULL;
    if (dump) { snprintf(fn, sizeof fn, "%s.fields", out); ff = fopen(fn, "wb"); if (!ff) { perror(fn); return 1; } }
    snprintf(fn, sizeof fn, "%s.ts", out); fts = fopen(fn, "w");
    fprintf(fts, "# t mean_u mean_v consumption_rate feed_rate (rates are integrals over x, averaged since last line)\n");

    const double sdt = sqrt(dt);
    double acc_cons = 0.0, acc_feed = 0.0; long acc_n = 0, nframes = 0;
    long interval = -1;

    for (long step = 0; step < nsteps; step++) {
        const double t = step * dt;
        /* feed field */
        if (drive == 0) {
            if (step == 0) for (int i = 0; i < N; i++) F[i] = F_mid;
        } else if (drive == 1) {
            if (step % sw_steps == 0) {
                interval++;
                if (interval > 0) for (int r = 0; r < nreg; r++) if (rng_unif(&rd) >= p_stay) state[r] = 1 - state[r];
                fwrite(state, 1, nreg, fdrv);
                for (int i = 0; i < N; i++) F[i] = state[i / Lr] ? F_hi : F_lo;
            }
        } else {
            for (int i = 0; i < N; i++) {
                long n = (long)floor(((i + 0.5) * dx - c * t) / Lr_len);
                F[i] = g[n - g_min] ? F_hi : F_lo;
            }
        }
        /* reaction, feed, noise; explicit V diffusion */
        double cons = 0.0, feed = 0.0;
        for (int i = 0; i < N; i++) {
            const double r = u[i] * v[i] * v[i], f = F[i] * (1.0 - u[i]);
            const int im = i ? i - 1 : N - 1, ip = i == N - 1 ? 0 : i + 1;
            double un = u[i] + dt * (f - r), vv = v[i] + dt * (r - kappa * v[i]) + av * (v[im] - 2 * v[i] + v[ip]);
            if (sigma_u > 0) un += sigma_u * sdt * rng_normal(&rn);
            if (sigma_v > 0 && v[i] > 0) vv += sigma_v * v[i] * sdt * rng_normal(&rn);
            yy[i] = un; vn[i] = vv < 0 ? 0 : vv;
            cons += r; feed += f;
        }
        acc_cons += cons * dx; acc_feed += feed * dx; acc_n++;
        /* implicit U diffusion */
        yy[0] /= mm[0];
        for (int i = 1; i < N; i++) yy[i] = (yy[i] + au * yy[i - 1]) / mm[i];
        for (int i = N - 2; i >= 0; i--) yy[i] -= cp[i] * yy[i + 1];
        {
            const double fac = (yy[0] - au * yy[N - 1] / gam) / zden;
            for (int i = 0; i < N; i++) { double x = yy[i] - fac * zz[i]; u[i] = x < 0 ? 0 : x; v[i] = vn[i]; }
        }
        /* output */
        if ((step + 1) % out_steps == 0) {
            double mu = 0, mv = 0;
            for (int i = 0; i < N; i++) { mu += u[i]; mv += v[i]; }
            fprintf(fts, "%.6f %.8g %.8g %.8g %.8g\n", (step + 1) * dt, mu / N, mv / N, acc_cons / acc_n, acc_feed / acc_n);
            acc_cons = acc_feed = 0.0; acc_n = 0;
            if (dump && step + 1 > burn_steps) {
                for (int i = 0; i < N; i++) { buf[i] = (float)u[i]; buf[N + i] = (float)v[i]; }
                fwrite(buf, sizeof(float), 2 * N, ff); nframes++;
            }
        }
    }
    /* checksum of the final state: lets a test confirm that writing frames changes nothing */
    uint64_t h = 1469598103934665603ULL;
    for (int i = 0; i < N; i++) {
        uint64_t a, b; memcpy(&a, &u[i], 8); memcpy(&b, &v[i], 8);
        h = (h ^ a) * 1099511628211ULL; h = (h ^ b) * 1099511628211ULL;
    }
    if (ff) fclose(ff);
    fclose(fts); fclose(fdrv);

    snprintf(fn, sizeof fn, "%s.meta.json", out);
    FILE *fm = fopen(fn, "w");
    fprintf(fm, "{\n \"model\": \"M01-rd-spots\", \"N\": %d, \"dx\": %.17g, \"dt\": %.17g, \"Du\": %.17g, \"Dv\": %.17g, \"kappa\": %.17g,\n", N, dx, dt, Du, Dv, kappa);
    fprintf(fm, " \"F_lo\": %.17g, \"F_hi\": %.17g, \"drive\": %d, \"Lr\": %d, \"t_switch\": %.17g, \"p_stay\": %.17g,\n", F_lo, F_hi, drive, Lr, t_switch, p_stay);
    fprintf(fm, " \"sigma_u\": %.17g, \"sigma_v\": %.17g, \"T\": %.17g, \"t_burn\": %.17g, \"t_out\": %.17g,\n", sigma_u, sigma_v, T, t_burn, t_out);
    fprintf(fm, " \"seed\": %llu, \"seed_drive\": %llu, \"n_init\": %d, \"noV\": %d, \"dump\": %d, \"u0\": %.17g, \"v_amp\": %.17g, \"u_dip\": %.17g,\n", (unsigned long long)seed, (unsigned long long)seed_drive, n_init, noV, dump, u0, v_amp, u_dip);
    fprintf(fm, " \"nreg\": %d, \"nsteps\": %ld, \"sw_steps\": %ld, \"out_steps\": %ld, \"burn_steps\": %ld, \"nframes\": %ld,\n", nreg, nsteps, sw_steps, out_steps, burn_steps, nframes);
    fprintf(fm, " \"n_intervals_written\": %ld, \"g_min\": %ld, \"g_len\": %ld, \"c\": %.17g,\n", drive == 1 ? interval + 1 : 0, g_min, g_len, drive == 2 ? c : 0.0);
    fprintf(fm, " \"final_checksum\": \"%016llx\"\n}\n", (unsigned long long)h);
    fclose(fm);
    (void)n_int;
    return 0;
}
