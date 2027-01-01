/* Cloth laid on a body and let fall: points held together by threads (each a length it wants to keep), pulled down, kept
 * out of the body and out of each other. cloth.py builds it, compiles this and reads the folds off. */
#include <math.h>
#include <stdlib.h>
#include <string.h>

typedef struct { const float *g; int n[3]; double lo[3], cell; } Grid;
static double at(const Grid *G, const double *p, double *d) {
  double f[3]; int i[3];
  for (int a = 0; a < 3; a++) { double q = (p[a] - G->lo[a]) / G->cell; if (q < 0) q = 0; if (q > G->n[a] - 1.001) q = G->n[a] - 1.001; i[a] = (int)q; f[a] = q - i[a]; }
  const int sy = G->n[2], sx = G->n[1] * G->n[2]; const float *o = G->g + i[0] * sx + i[1] * sy + i[2];
  double c00 = o[0] + (o[1] - o[0]) * f[2], c01 = o[sy] + (o[sy + 1] - o[sy]) * f[2], c10 = o[sx] + (o[sx + 1] - o[sx]) * f[2], c11 = o[sx + sy] + (o[sx + sy + 1] - o[sx + sy]) * f[2];
  double c0 = c00 + (c01 - c00) * f[1], c1 = c10 + (c11 - c10) * f[1];
  d[0] = c1 - c0; d[1] = (c01 - c00) * (1 - f[0]) + (c11 - c10) * f[0];
  double e00 = o[1] - o[0], e01 = o[sy + 1] - o[sy], e10 = o[sx + 1] - o[sx], e11 = o[sx + sy + 1] - o[sx + sy];
  d[2] = (e00 * (1 - f[1]) + e01 * f[1]) * (1 - f[0]) + (e10 * (1 - f[1]) + e11 * f[1]) * f[0];
  double l = sqrt(d[0] * d[0] + d[1] * d[1] + d[2] * d[2]) + 1e-12; for (int a = 0; a < 3; a++) d[a] /= l;
  return c0 + (c1 - c0) * f[0];
}

/* X: n points (moved in place); w: how free each is (0: held); m threads E with lengths L0 -> L1, strength K, and B: 1 if it
 * only keeps the cloth from bending (it may stretch). up, reach: the held point each hangs from and how far it can get from it. thick: how near two layers may come. */
void drape(int n, double *X, const double *w, int m, const int *E, const double *L0, const double *L1, const double *K, const unsigned char *B, const int *up, const double *reach, const float *grid, const int *gn, const double *glo, double gcell, double off, double grip, double weight, double thick, int steps, int rounds) {
  Grid G = { grid, { gn[0], gn[1], gn[2] }, { glo[0], glo[1], glo[2] }, gcell };
  double *P = malloc(sizeof(double) * 3 * n), *V = calloc(3 * n, sizeof(double)), *R = malloc(sizeof(double) * 3 * n); memcpy(R, X, sizeof(double) * 3 * n);
  const double dt = 1. / 120; int H = 1; while (H < 2 * n) H <<= 1; int *head = malloc(sizeof(int) * H), *next = malloc(sizeof(int) * n);
  for (int s = 0; s < steps; s++) {
    double k = s < steps * .45 ? s / (steps * .45) : 1., calm = s > steps * .8 ? .90 : .985;
    for (int i = 0; i < n; i++) for (int a = 0; a < 3; a++) { V[3 * i + a] *= calm; if (a == 1) V[3 * i + 1] -= weight * dt; P[3 * i + a] = w[i] > 0 ? X[3 * i + a] + V[3 * i + a] * dt : X[3 * i + a]; }
    for (int r = 0; r < rounds; r++) {
      for (int f = 0; f < m; f++) { /* down the cloth and up again, so a pull runs through all of it */
        int e = r & 1 ? m - 1 - f : f, i = E[2 * e], j = E[2 * e + 1]; double W = w[i] + w[j]; if (W == 0) continue;
        double *p = P + 3 * i, *q = P + 3 * j, x = p[0] - q[0], y = p[1] - q[1], z = p[2] - q[2], l = sqrt(x * x + y * y + z * z) + 1e-12, L = L0[e] + (L1[e] - L0[e]) * k;
        if (B[e] && l > L) continue;
        double c = K[e] * (l - L) / (l * W); double ci = c * w[i], cj = c * w[j]; p[0] -= ci * x; p[1] -= ci * y; p[2] -= ci * z; q[0] += cj * x; q[1] += cj * y; q[2] += cj * z;
      }
      for (int i = 0; i < n; i++) if (up[i] >= 0 && w[i] > 0) {
        double *p = P + 3 * i, *q = P + 3 * up[i], x = p[0] - q[0], y = p[1] - q[1], z = p[2] - q[2], l = x * x + y * y + z * z; if (l <= reach[i] * reach[i]) continue;
        l = 1 - reach[i] / sqrt(l); p[0] -= l * x; p[1] -= l * y; p[2] -= l * z;
      }
      if (r % 2 == 1 || r == rounds - 1) for (int i = 0; i < n; i++) if (w[i] > 0) {
        double d[3], *p = P + 3 * i, h = at(&G, p, d); if (h < off) for (int a = 0; a < 3; a++) p[a] += d[a] * (off - h);
        if (h < off + .0008 && r == rounds - 1) { double *x = X + 3 * i, t[3], u = 0; for (int a = 0; a < 3; a++) { t[a] = p[a] - x[a]; u += t[a] * d[a]; } for (int a = 0; a < 3; a++) p[a] -= grip * (t[a] - u * d[a]); }
      }
    }
    if (thick > 0) { /* two layers do not pass through each other */
      memset(head, -1, sizeof(int) * H); double c = thick;
      #define CELL(a, b, d) ((((unsigned)(a) * 73856093u) ^ ((unsigned)(b) * 19349663u) ^ ((unsigned)(d) * 83492791u)) & (H - 1))
      for (int i = 0; i < n; i++) { int h = CELL((int)floor(P[3 * i] / c), (int)floor(P[3 * i + 1] / c), (int)floor(P[3 * i + 2] / c)); next[i] = head[h]; head[h] = i; }
      for (int i = 0; i < n; i++) { int a = (int)floor(P[3 * i] / c), b = (int)floor(P[3 * i + 1] / c), d = (int)floor(P[3 * i + 2] / c);
        for (int o = 0; o < 27; o++) for (int j = head[CELL(a + o % 3 - 1, b + o / 3 % 3 - 1, d + o / 9 - 1)]; j >= 0; j = next[j]) if (j > i && w[i] + w[j] > 0) {
          double *p = P + 3 * i, *q = P + 3 * j, x = p[0] - q[0], y = p[1] - q[1], z = p[2] - q[2], l = x * x + y * y + z * z; if (l > c * c || l < 1e-14) continue;
          double *u = R + 3 * i, *v = R + 3 * j, e = (u[0] - v[0]) * (u[0] - v[0]) + (u[1] - v[1]) * (u[1] - v[1]) + (u[2] - v[2]) * (u[2] - v[2]); if (e < 4 * c * c) continue;
          l = sqrt(l); double f = .5 * (c - l) / l / (w[i] + w[j]), fi = f * w[i], fj = f * w[j]; p[0] += fi * x; p[1] += fi * y; p[2] += fi * z; q[0] -= fj * x; q[1] -= fj * y; q[2] -= fj * z;
        } }
    }
    for (int i = 0; i < 3 * n; i++) { double v = (P[i] - X[i]) / dt; if (v > 2) v = 2; if (v < -2) v = -2; V[i] = v; X[i] = P[i]; }
  }
  free(P); free(V); free(R); free(head); free(next);
}
