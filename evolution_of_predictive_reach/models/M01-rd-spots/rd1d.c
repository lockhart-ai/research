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
 *   3  jump rotation (added in I008; see SPEC.md): regions of Lr cells with
 *      fixed boundaries; a binary pattern g on the nreg regions, half of them
 *      high, drawn once from the drive stream; at every switch the whole
 *      pattern is rotated by jump_s regions, so the level of region j in
 *      interval k is g[(j - jump_s k) mod nreg]. The feed at a step is a
 *      function of the pattern, jump_s and the step count only. jump_s may
 *      be changed on restart (the levels in force are kept and rotated by
 *      the new jump_s from the next switch on).
 *
 * Time stepping: reaction, feed, noise and V diffusion explicit Euler
 * (Euler-Maruyama); U diffusion backward Euler (periodic tridiagonal solve).
 *
 * Restart facility (added in I002; see SPEC.md). The full state (both
 * fields, the drive's state, both random streams, the step counter) can be
 * written at chosen times and a run can be restarted from such a file. A
 * restart with no further option continues the uninterrupted run bit for
 * bit. Options on restart change the initial condition of the continuation
 * or the drive's future realisation; none of them changes the equations
 * above:
 *   reseed_noise=1   fresh noise stream (from seed) from that moment
 *   reseed_drive=1   fresh drive stream (from seed_drive) from that moment;
 *                    the levels in force (drive 1) or already inside the
 *                    domain (drive 2) are kept
 *   sub_u=, sub_v=   replace u and/or v by the field of another state file,
 *                    on the cells where sub_mask (N bytes) is non-zero, or
 *                    everywhere if no mask is given
 *   alt_seed, alt_W, alt_class, alt_nclass (drive 2 only): on the cells i
 *                    with (i / alt_W) % alt_nclass == alt_class the feed
 *                    follows an independent travelling sequence of the same
 *                    law and speed; elsewhere it is unchanged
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
/* restart facility (I002) */
static char restart[1024] = "", sub_u[1024] = "", sub_v[1024] = "", sub_mask[1024] = "", save_times[4096] = "";
static int reseed_noise = 0, reseed_drive = 0, init_frame = 0;
static int alt_W = 0, alt_class = 0, alt_nclass = 4;
static uint64_t alt_seed = 0;
static double T_drive = 0.0; /* drive 2: draw the sequence for times up to max(T, T_drive) */
/* jump rotation (I008): regions moved per switch, and the number of switch lags over which the pattern's
   pair counts are balanced (see draw_jump_pattern) */
static int jump_s = 1, jump_lags = 3;
static char jump_set[64] = "1,3,5"; /* the jumps for which the pattern's pair counts are balanced */

#define STATE_VERSION 1
typedef struct {
    char magic[8];
    int32_t version, N, drive, nreg, Lr, pad0;
    int64_t step, interval, g_min, g_len;
    double dx, dt, Du, Dv, kappa, F_lo, F_hi, t_switch, p_stay, sigma_u, sigma_v;
    uint64_t rn_s[4]; int32_t rn_have, pad1; double rn_spare;
    uint64_t rd_s[4]; int32_t rd_have, pad2; double rd_spare;
    double acc_cons, acc_feed; int64_t acc_n;
} state_hdr_t;   /* followed by u[N], v[N] (double), then the drive's state:
                    drive 1: level[nreg] (int8); drive 2: g[g_len] (int8) */

static int read_hdr(FILE *f, const char *name, state_hdr_t *h) {
    if (fread(h, sizeof *h, 1, f) != 1 || memcmp(h->magic, "M01STATE", 8) || h->version != STATE_VERSION) {
        fprintf(stderr, "%s: not an M01 state file of version %d\n", name, STATE_VERSION); return 1;
    }
    return 0;
}
/* read one field (0: u, 1: v) of a state file with n cells into dst */
static int read_field(const char *name, int which, int n, double *dst) {
    FILE *f = fopen(name, "rb"); state_hdr_t h;
    if (!f) { perror(name); return 1; }
    if (read_hdr(f, name, &h)) { fclose(f); return 1; }
    if (h.N != n) { fprintf(stderr, "%s: N = %d, expected %d\n", name, h.N, n); fclose(f); return 1; }
    if (fseek(f, (long)(sizeof h + (which ? sizeof(double) * n : 0)), SEEK_SET) || fread(dst, sizeof(double), n, f) != (size_t)n) {
        fprintf(stderr, "%s: short read\n", name); fclose(f); return 1;
    }
    fclose(f); return 0;
}

static void usage(void) {
    fprintf(stderr,
      "rd1d key=value ...\n"
      " N dx dt Du Dv kappa F_lo F_hi drive(0|1|2|3) Lr(cells) t_switch p_stay\n"
      " sigma_u sigma_v T t_burn t_out seed seed_drive n_init noV(0|1) dump(0|1) out\n"
      " u0 v_amp u_dip (initial condition, for tests)\n"
      " save_times=t1,t2,... (write <out>.s<step>.state after the step ending at each time)\n"
      " restart=<state file> [reseed_noise=1] [reseed_drive=1] [sub_u=<state>] [sub_v=<state>] [sub_mask=<N bytes>]\n"
      " init_frame(0|1) T_drive; drive 2 only: alt_seed alt_W(cells) alt_class alt_nclass\n"
      " drive 3 only: jump_s (regions per switch, may be negative, may differ on restart) jump_lags jump_set(e.g. 1,3,5)\n");
}
static int parse(int argc, char **argv) {
    for (int i = 1; i < argc; i++) {
        char *eq = strchr(argv[i], '=');
        if (!eq) { usage(); return 1; }
        *eq = 0; const char *k = argv[i], *v = eq + 1;
#define D(name) else if (!strcmp(k, #name)) name = atof(v)
#define I(name) else if (!strcmp(k, #name)) name = atoi(v)
        if (!strcmp(k, "out")) { strncpy(out, v, sizeof(out) - 1); }
        else if (!strcmp(k, "restart")) { strncpy(restart, v, sizeof(restart) - 1); }
        else if (!strcmp(k, "sub_u")) { strncpy(sub_u, v, sizeof(sub_u) - 1); }
        else if (!strcmp(k, "sub_v")) { strncpy(sub_v, v, sizeof(sub_v) - 1); }
        else if (!strcmp(k, "sub_mask")) { strncpy(sub_mask, v, sizeof(sub_mask) - 1); }
        else if (!strcmp(k, "save_times")) { strncpy(save_times, v, sizeof(save_times) - 1); }
        else if (!strcmp(k, "alt_seed")) alt_seed = strtoull(v, 0, 10);
        else if (!strcmp(k, "jump_set")) { strncpy(jump_set, v, sizeof(jump_set) - 1); }
        I(reseed_noise); I(reseed_drive); I(init_frame); I(alt_W); I(alt_class); I(alt_nclass); D(T_drive); I(jump_s); I(jump_lags);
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

/* Jump rotation (drive 3): draw the pattern. A uniformly random arrangement
   of nreg/2 high and nreg/2 low regions is redrawn until the number of
   unequal cyclic pairs (g[j] != g[j+d]) equals nreg/2 at every separation
   d = |s m| mod nreg (taken as the shorter way round), s in the set given by
   jump_set (default {1, 3, 5}; up to 4 jumps), m = 1..lags. With m = 1 this is "equal numbers of unequal pairs at
   separations 1, 3 and 5": the number of regions that change level at a
   switch is nreg/2 for every jump of 1, 3 or 5 regions. With m up to lags
   the same holds for the number of regions whose level differs from the one
   they had m switches earlier, so that the sequence of levels at a point has
   the pair statistics of independent fair draws up to that lag, whatever the
   jump. Uses only the drive stream. Returns the number of draws, 0 on failure. */
static long draw_jump_pattern(rng_t *r, signed char *g, int nreg, int lags, const char *set) {
    int base[4], nbase = 0;
    for (const char *p = set; *p && nbase < 4; ) {
        char *e; long q = strtol(p, &e, 10);
        if (e == p) break;
        base[nbase++] = (int)(q < 0 ? -q : q);
        p = *e == ',' ? e + 1 : e;
    }
    if (nbase == 0) return 0;
    int sep[64], nsep = 0;
    for (int m = 1; m <= lags; m++) for (int b = 0; b < nbase; b++) {
        int d = (base[b] * m) % nreg; if (d > nreg - d) d = nreg - d;
        int seen = d == 0;
        for (int q = 0; q < nsep; q++) seen |= sep[q] == d;
        if (!seen && nsep < 64) sep[nsep++] = d;
    }
    for (long tries = 1; tries <= 200000000L; tries++) {
        for (int j = 0; j < nreg; j++) g[j] = j < nreg / 2;
        for (int j = nreg - 1; j > 0; j--) { /* Fisher-Yates */
            int q = (int)(rng_unif(r) * (j + 1)); if (q > j) q = j;
            signed char t = g[j]; g[j] = g[q]; g[q] = t;
        }
        int ok = 1;
        for (int q = 0; q < nsep && ok; q++) {
            int n = 0;
            for (int j = 0; j < nreg; j++) n += g[j] != g[(j + sep[q]) % nreg];
            ok = n == nreg / 2;
        }
        if (ok) return tries;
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
    signed char *state = malloc(nreg), *jump_tmp = malloc(nreg);

    /* drive bookkeeping */
    const long n_int = nsteps / sw_steps + 2;
    signed char *g = NULL; long g_min = 0, g_len = 0;
    char fn[1100];
    FILE *fdrv = NULL;
    snprintf(fn, sizeof fn, "%s.drive", out);
    fdrv = fopen(fn, "wb");
    if (!fdrv) { perror(fn); return 1; }
    const double Tg = T_drive > T ? T_drive : T;
    long step0 = 0, interval = -1, jump_draws = 0;
    double acc_cons = 0.0, acc_feed = 0.0; long acc_n = 0;
    const int restarted = restart[0] != 0;
    if (restarted) {
        /* load the full state; every physical parameter must match */
        FILE *fs = fopen(restart, "rb"); state_hdr_t h;
        if (!fs) { perror(restart); return 1; }
        if (read_hdr(fs, restart, &h)) return 1;
        if (h.N != N || h.drive != drive || h.nreg != nreg || h.Lr != Lr || h.dx != dx || h.dt != dt || h.Du != Du ||
            h.Dv != Dv || h.kappa != kappa || h.F_lo != F_lo || h.F_hi != F_hi || h.t_switch != t_switch ||
            h.p_stay != p_stay || h.sigma_u != sigma_u || h.sigma_v != sigma_v) {
            fprintf(stderr, "%s: parameters differ from those of the run that wrote the state\n", restart); return 1;
        }
        step0 = h.step; interval = h.interval; acc_cons = h.acc_cons; acc_feed = h.acc_feed; acc_n = h.acc_n;
        memcpy(rn.s, h.rn_s, sizeof rn.s); rn.have = h.rn_have; rn.spare = h.rn_spare;
        memcpy(rd.s, h.rd_s, sizeof rd.s); rd.have = h.rd_have; rd.spare = h.rd_spare;
        if (fread(u, sizeof(double), N, fs) != (size_t)N || fread(v, sizeof(double), N, fs) != (size_t)N) { fprintf(stderr, "%s: short read\n", restart); return 1; }
        if (drive == 1 || drive == 3) {
            if (fread(state, 1, nreg, fs) != (size_t)nreg) { fprintf(stderr, "%s: short read\n", restart); return 1; }
        } else if (drive == 2) {
            g_min = h.g_min; g_len = h.g_len;
            if ((long)floor((0.0 - c * (T + dt)) / Lr_len) - 2 < g_min) { fprintf(stderr, "T is beyond the range for which the travelling sequence was drawn (use T_drive in the first run)\n"); return 1; }
            g = malloc(g_len);
            if (fread(g, 1, g_len, fs) != (size_t)g_len) { fprintf(stderr, "%s: short read\n", restart); return 1; }
        }
        fclose(fs);
        if (step0 > nsteps) { fprintf(stderr, "state is later than T\n"); return 1; }
        if (reseed_noise) rng_seed(&rn, seed * 2654435761ULL + 12345ULL);
        if (reseed_drive) {
            rng_seed(&rd, seed_drive * 40503ULL + 999ULL);
            if (drive == 2) {
                /* keep what is inside the domain now; redraw everything that has not entered yet */
                const long n_edge = (long)floor((0.5 * dx - c * (step0 * dt)) / Lr_len);
                for (long n = n_edge - 1; n >= g_min; n--) g[n - g_min] = rng_unif(&rd) < 0.5 ? 0 : 1;
            }
        }
        if (drive == 2) fwrite(g, 1, g_len, fdrv);
    } else if (drive == 2) {
        g_min = (long)floor((0.0 - c * (Tg + dt)) / Lr_len) - 2;
        g_len = nreg - g_min + 2;
        g = malloc(g_len);
        for (long i = 0; i < g_len; i++) g[i] = rng_unif(&rd) < 0.5 ? 0 : 1;
        fwrite(g, 1, g_len, fdrv);
    } else if (drive == 3) {
        if (nreg % 4 || nreg < 12 || jump_lags < 1) { fprintf(stderr, "drive 3 needs a number of regions that is a multiple of 4 and at least 12, and jump_lags >= 1\n"); return 1; }
        jump_draws = draw_jump_pattern(&rd, state, nreg, jump_lags, jump_set);
        if (!jump_draws) { fprintf(stderr, "drive 3: no pattern with the required pair counts found\n"); return 1; }
    } else {
        for (int r = 0; r < nreg; r++) state[r] = rng_unif(&rd) < 0.5 ? 0 : 1;
    }
    /* drive 2: an independent sequence of the same law on a comb of cells (see header) */
    signed char *g_alt = NULL; unsigned char *alt_cell = NULL;
    const int alt_on = drive == 2 && alt_W > 0;
    if (alt_on) {
        rng_t ra; rng_seed(&ra, alt_seed * 69069ULL + 4242ULL);
        g_alt = malloc(g_len); alt_cell = malloc(N);
        for (long i = 0; i < g_len; i++) g_alt[i] = rng_unif(&ra) < 0.5 ? 0 : 1;
        for (int i = 0; i < N; i++) alt_cell[i] = (i / alt_W) % alt_nclass == alt_class;
        fwrite(g_alt, 1, g_len, fdrv);
    }

    /* initial condition: u = u0, v = 0, plus n_init localised perturbations
       (a dip in u and, unless noV, a bump in v). Passive runs use n_init=0. */
    if (!restarted) for (int i = 0; i < N; i++) { u[i] = u0; v[i] = 0.0; }
    for (int j = 0; j < n_init && !restarted; j++) {
        double x0 = (j + 0.5) * N * dx / n_init;
        for (int i = 0; i < N; i++) {
            double d = fabs((i + 0.5) * dx - x0); if (d > 0.5 * N * dx) d = N * dx - d;
            double b = exp(-d * d / (2 * 0.5 * 0.5));
            if (!noV) v[i] += v_amp * b;
            u[i] -= u_dip * b;
        }
    }

    /* field substitution from another state file (restart only) */
    long n_sub = 0;
    if (sub_u[0] || sub_v[0]) {
        if (!restarted) { fprintf(stderr, "sub_u and sub_v need restart\n"); return 1; }
        unsigned char *mask = malloc(N); double *tmp = malloc(sizeof(double) * N);
        memset(mask, 1, N);
        if (sub_mask[0]) {
            FILE *fk = fopen(sub_mask, "rb");
            if (!fk || fread(mask, 1, N, fk) != (size_t)N) { fprintf(stderr, "%s: cannot read %d mask bytes\n", sub_mask, N); return 1; }
            fclose(fk);
        }
        for (int i = 0; i < N; i++) n_sub += mask[i] != 0;
        if (sub_u[0]) { if (read_field(sub_u, 0, N, tmp)) return 1; for (int i = 0; i < N; i++) if (mask[i]) u[i] = tmp[i]; }
        if (sub_v[0]) { if (read_field(sub_v, 1, N, tmp)) return 1; for (int i = 0; i < N; i++) if (mask[i]) v[i] = tmp[i]; }
        free(mask); free(tmp);
    }
    /* times at which the state is written */
    long save_step[256]; int n_save = 0;
    for (char *p = save_times; *p && n_save < 256; ) {
        char *e; double ts = strtod(p, &e);
        if (e == p) break;
        save_step[n_save++] = (long)floor(ts / dt + 0.5);
        p = *e == ',' ? e + 1 : e;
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
    long nframes = 0, n_log = 0;
    const long eff_burn = restarted && step0 > burn_steps ? step0 : burn_steps;
    if (dump && init_frame) { /* the fields as they stand before the first step (after any substitution) */
        for (int i = 0; i < N; i++) { buf[i] = (float)u[i]; buf[N + i] = (float)v[i]; }
        fwrite(buf, sizeof(float), 2 * N, ff); nframes++;
    }

    for (long step = step0; step < nsteps; step++) {
        const double t = step * dt;
        /* feed field */
        if (drive == 0) {
            if (step == step0) for (int i = 0; i < N; i++) F[i] = F_mid;
        } else if (drive == 1) {
            if (step % sw_steps == 0) {
                interval++;
                if (interval > 0) for (int r = 0; r < nreg; r++) if (rng_unif(&rd) >= p_stay) state[r] = 1 - state[r];
                fwrite(state, 1, nreg, fdrv); n_log++;
                for (int i = 0; i < N; i++) F[i] = state[i / Lr] ? F_hi : F_lo;
            } else if (step == step0) { /* restart inside an interval: the stored levels are in force */
                fwrite(state, 1, nreg, fdrv); n_log++;
                for (int i = 0; i < N; i++) F[i] = state[i / Lr] ? F_hi : F_lo;
            }
        } else if (drive == 3) {
            /* jump rotation: at a switch the levels move jump_s regions; nothing else is consulted */
            if (step % sw_steps == 0) {
                interval++;
                if (interval > 0) {
                    for (int r = 0; r < nreg; r++) jump_tmp[r] = state[(((r - jump_s) % nreg) + nreg) % nreg];
                    memcpy(state, jump_tmp, nreg);
                }
                fwrite(state, 1, nreg, fdrv); n_log++;
                for (int i = 0; i < N; i++) F[i] = state[i / Lr] ? F_hi : F_lo;
            } else if (step == step0) { /* restart inside an interval: the stored levels are in force */
                fwrite(state, 1, nreg, fdrv); n_log++;
                for (int i = 0; i < N; i++) F[i] = state[i / Lr] ? F_hi : F_lo;
            }
        } else {
            for (int i = 0; i < N; i++) {
                long n = (long)floor(((i + 0.5) * dx - c * t) / Lr_len);
                F[i] = ((alt_on && alt_cell[i]) ? g_alt[n - g_min] : g[n - g_min]) ? F_hi : F_lo;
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
            if (dump && step + 1 > eff_burn) {
                for (int i = 0; i < N; i++) { buf[i] = (float)u[i]; buf[N + i] = (float)v[i]; }
                fwrite(buf, sizeof(float), 2 * N, ff); nframes++;
            }
        }
        /* write the full state */
        for (int k = 0; k < n_save; k++) if (save_step[k] == step + 1) {
            state_hdr_t h; memset(&h, 0, sizeof h);
            memcpy(h.magic, "M01STATE", 8); h.version = STATE_VERSION; h.N = N; h.drive = drive; h.nreg = nreg; h.Lr = Lr;
            h.step = step + 1; h.interval = interval; h.g_min = g_min; h.g_len = g_len;
            h.dx = dx; h.dt = dt; h.Du = Du; h.Dv = Dv; h.kappa = kappa; h.F_lo = F_lo; h.F_hi = F_hi; h.t_switch = t_switch;
            h.p_stay = p_stay; h.sigma_u = sigma_u; h.sigma_v = sigma_v;
            memcpy(h.rn_s, rn.s, sizeof rn.s); h.rn_have = rn.have; h.rn_spare = rn.spare;
            memcpy(h.rd_s, rd.s, sizeof rd.s); h.rd_have = rd.have; h.rd_spare = rd.spare;
            h.acc_cons = acc_cons; h.acc_feed = acc_feed; h.acc_n = acc_n;
            snprintf(fn, sizeof fn, "%s.s%ld.state", out, step + 1);
            FILE *fs = fopen(fn, "wb");
            if (!fs) { perror(fn); return 1; }
            fwrite(&h, sizeof h, 1, fs); fwrite(u, sizeof(double), N, fs); fwrite(v, sizeof(double), N, fs);
            if (drive == 1 || drive == 3) fwrite(state, 1, nreg, fs);
            if (drive == 2) fwrite(g, 1, g_len, fs);
            fclose(fs);
            break;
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
    fprintf(fm, " \"nreg\": %d, \"nsteps\": %ld, \"sw_steps\": %ld, \"out_steps\": %ld, \"burn_steps\": %ld, \"nframes\": %ld,\n", nreg, nsteps, sw_steps, out_steps, eff_burn, nframes);
    fprintf(fm, " \"n_intervals_written\": %ld, \"g_min\": %ld, \"g_len\": %ld, \"c\": %.17g,\n", (drive == 1 || drive == 3) ? n_log : 0, g_min, g_len, drive == 2 ? c : 0.0);
    fprintf(fm, " \"restart\": \"%s\", \"restart_step\": %ld, \"first_interval\": %ld, \"reseed_noise\": %d, \"reseed_drive\": %d, \"init_frame\": %d,\n", restart, step0, (drive == 1 || drive == 3) ? interval + 1 - n_log : 0, reseed_noise, reseed_drive, dump ? init_frame : 0);
    fprintf(fm, " \"sub_u\": \"%s\", \"sub_v\": \"%s\", \"sub_mask\": \"%s\", \"n_sub\": %ld, \"save_times\": \"%s\", \"T_drive\": %.17g,\n", sub_u, sub_v, sub_mask, n_sub, save_times, T_drive);
    fprintf(fm, " \"alt_seed\": %llu, \"alt_W\": %d, \"alt_class\": %d, \"alt_nclass\": %d,\n", (unsigned long long)alt_seed, alt_on ? alt_W : 0, alt_class, alt_nclass);
    if (drive == 3) fprintf(fm, " \"jump_s\": %d, \"jump_lags\": %d, \"jump_draws\": %ld, \"jump_set\": \"%s\",\n", jump_s, jump_lags, jump_draws, jump_set);
    fprintf(fm, " \"final_checksum\": \"%016llx\"\n}\n", (unsigned long long)h);
    fclose(fm);
    (void)n_int;
    return 0;
}
