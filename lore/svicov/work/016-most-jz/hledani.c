/* 016 v3: A* hledání trasy most → F na rastru 3 m. Volá ho hledani_trasy.py (vstup/výstup přes soubor).
 * Stav = (buňka, směr po 45°, výška nivelety po DZ relativně k terénu, zatáčkový stav).
 * Zatáčkový stav: 0 = volno; jinak (znaménko s, součet zatáčení a po 45° v 1..4, c rovných kroků od zatáčky).
 * Zatáčka opačným směrem je zakázaná, dokud neuběhne K rovných kroků (zákaz S-ohybu);
 * součet zatáčení jedním směrem, dokud mezi zatáčkami není K rovných kroků, je nejvýš 180° (zákaz smyčky);
 * při dosažení 135° se platí HP (obrat). Dlouhý plynulý oblouk se tak počítá přísně jako obrat.
 * Kroky: rovně 3 m s dz 0,25/0,5 m; šikmo 4,24 m s dz 0,5/0,75 m; v zatáčce i dz 0.
 * Mez: z − Hmin(r 2 m) ≤ NASYP, Hmax(r 2 m) − z ≤ VYKOP, terén pod hladinou a maska zakázané.
 * Mez výkopu je pole (u staveb 1 m). Cena: délka + W·(násyp + 0,3·výkop) na ose + T·zatáčka + HP·obrat;
 * heuristika = vzdálenost k F. */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <math.h>
#include <string.h>

typedef struct { float c; uint32_t s; } item;
static item *hp; static size_t hn, hcap;
static void push(float c, uint32_t s) {
    if (hn == hcap) { hcap = hcap ? hcap * 2 : 1 << 20; hp = realloc(hp, hcap * sizeof(item)); if (!hp) { perror("heap"); exit(2); } }
    size_t i = hn++; while (i) { size_t p = (i - 1) / 2; if (hp[p].c <= c) break; hp[i] = hp[p]; i = p; }
    hp[i].c = c; hp[i].s = s;
}
static item pop(void) {
    item r = hp[0], x = hp[--hn]; size_t i = 0;
    for (;;) { size_t a = 2 * i + 1; if (a >= hn) break; if (a + 1 < hn && hp[a + 1].c < hp[a].c) a++; if (hp[a].c >= x.c) break; hp[i] = hp[a]; i = a; }
    hp[i] = x; return r;
}

int main(int argc, char **argv) {
    if (argc < 3) { fprintf(stderr, "hledani VSTUP VYSTUP\n"); return 1; }
    FILE *f = fopen(argv[1], "rb"); int32_t NX, NY, K, NS; float G, DZ, deck, NASYP, VYKOP, W, T, fx, fy, zF;
    fread(&NX, 4, 1, f); fread(&NY, 4, 1, f); fread(&K, 4, 1, f); fread(&NS, 4, 1, f);
    float par[11]; fread(par, 4, 11, f);
    G = par[0]; DZ = par[1]; deck = par[2]; NASYP = par[3]; VYKOP = par[4]; W = par[5]; T = par[6]; fx = par[7]; fy = par[8]; zF = par[9];
    float HP = par[10];                                   /* cena za obrat (shluk zatáček ≥ 135°) */
    size_t NC = (size_t)NX * NY;
    float *Hc = malloc(NC * 4), *Hmin = malloc(NC * 4), *Hmax = malloc(NC * 4); uint8_t *mask = malloc(NC); float *vyk = malloc(NC * 4);
    fread(Hc, 4, NC, f); fread(Hmin, 4, NC, f); fread(Hmax, 4, NC, f); fread(mask, 1, NC, f); fread(vyk, 4, NC, f);
    int32_t *st = malloc(NS * 12); fread(st, 12, NS, f); fclose(f);
    int NR = (int)lroundf((NASYP + VYKOP) / DZ) + 2, NT = 8 * K + 1, ND = 8;
    size_t NSTATE = NC * ND * NR * NT;
    float *dist = malloc(NSTATE * 4); uint32_t *prev = malloc(NSTATE * 4);
    if (!dist || !prev) { perror("mem"); return 2; }
    for (size_t q = 0; q < NSTATE; q++) dist[q] = INFINITY;
    int *hk = malloc(NC * sizeof(int)); int off = (int)lroundf(VYKOP / DZ);
    for (size_t c = 0; c < NC; c++) hk[c] = (int)lroundf((Hc[c] - deck) / DZ);
    #define IDX(i, j, d, r, t) (((((size_t)(j) * NX + (i)) * ND + (d)) * NR + (r)) * NT + (t))
    static const int DX[8] = {1, 1, 0, -1, -1, -1, 0, 1}, DY[8] = {0, 1, 1, 1, 0, -1, -1, -1};
    int fi = (int)lroundf(fx), fj = (int)lroundf(fy), kF = (int)lroundf((zF - deck) / DZ);
    for (int n = 0; n < NS; n++) {
        int i = st[3 * n], j = st[3 * n + 1]; float c0; memcpy(&c0, &st[3 * n + 2], 4);
        size_t c = (size_t)j * NX + i; int r = 0 - hk[c] + off;     /* z = deck */
        if (r < 0 || r >= NR) continue;
        for (int d = 0; d < 8; d++) { size_t q = IDX(i, j, d, r, 0); dist[q] = c0; prev[q] = UINT32_MAX; push(c0 + G * hypotf(i - fx, j - fy), (uint32_t)q); }
    }
    size_t best = SIZE_MAX; long pops = 0;
    while (hn) {
        item it = pop(); uint32_t q = it.s;
        size_t t = q % NT, r = q / NT % NR, d = q / NT / NR % ND, c = q / NT / NR / ND; int i = c % NX, j = c / NX;
        float g = dist[q];
        if (it.c > g + G * hypotf(i - fx, j - fy) + 1e-3f) continue;
        pops++;
        int kabs = (int)r + hk[c] - off;
        if (abs(i - fi) <= 1 && abs(j - fj) <= 1 && abs(kabs - kF) <= 2 && (d == 1 || d == 2)) { best = q; break; }
        int sgn = 0, acc = 0, cnt = 0;
        if (t) { int u = (int)t - 1; cnt = u % K + 1; acc = u / K % 4 + 1; sgn = u / K / 4 ? -1 : 1; }
        for (int dd = -1; dd <= 1; dd++) {
            if (dd && sgn && dd != sgn) continue;               /* S-ohyb */
            if (dd && sgn && acc >= 4) continue;                /* víc než 180° = smyčka */
            int nt;
            #define ENC(s, a, c) (1 + (((s) < 0 ? 4 : 0) + (a) - 1) * K + (c) - 1)
            if (dd) nt = sgn ? ENC(sgn, acc + 1, 1) : ENC(dd, 1, 1);
            else if (!sgn || cnt >= K) nt = 0;
            else nt = ENC(sgn, acc, cnt + 1);   /* součet platí, dokud neuběhne K rovných kroků */
            int nd = ((int)d + dd + 8) % 8, ni = i + DX[nd], nj = j + DY[nd];
            if (ni < 0 || nj < 0 || ni >= NX || nj >= NY) continue;
            size_t nc = (size_t)nj * NX + ni; if (mask[nc]) continue;
            float L = G * ((nd & 1) ? 1.41421356f : 1.f);
            float dzs[3]; int nz = 0;
            if (nd & 1) { dzs[nz++] = .5f; dzs[nz++] = .75f; } else { dzs[nz++] = .25f; dzs[nz++] = .5f; }
            if (dd) dzs[nz++] = 0.f;
            for (int a = 0; a < nz; a++) {
                int nk = kabs + (int)lroundf(dzs[a] / DZ); if (nk > kF + 2) continue;
                float z = deck + nk * DZ;
                if (z - Hmin[nc] > NASYP || Hmax[nc] - z > vyk[nc]) continue;
                int nr = nk - hk[nc] + off; if (nr < 0 || nr >= NR) continue;
                float e = z - Hc[nc];
                float ng = g + L + W * (e > 0 ? e : -.3f * e) + T * (dd ? 1.f : 0.f) + (dd && sgn && acc == 2 ? HP : 0.f);
                size_t nq = IDX(ni, nj, nd, nr, nt);
                if (ng < dist[nq]) { dist[nq] = ng; prev[nq] = q; push(ng + G * hypotf(ni - fx, nj - fy), (uint32_t)nq); }
            }
        }
    }
    FILE *o = fopen(argv[2], "w");
    if (best == SIZE_MAX) { fprintf(o, "NENALEZENO %ld\n", pops); fclose(o); return 0; }
    fprintf(o, "CENA %f %ld\n", dist[best], pops);
    size_t q = best; int n = 0; size_t *path = malloc(sizeof(size_t) * 100000);
    while (q != UINT32_MAX && n < 100000) { path[n++] = q; q = prev[q]; }
    for (int m = n - 1; m >= 0; m--) {
        size_t p = path[m], r = p / NT % NR, d = p / NT / NR % ND, c = p / NT / NR / ND;
        fprintf(o, "%d %d %d %d\n", (int)(c % NX), (int)(c / NX), (int)d, (int)r + hk[c] - off);
    }
    fclose(o); return 0;
}
