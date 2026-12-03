// SPDX-License-Identifier: AGPL-3.0-only
// © Anibal Edelberto Amiot — 4 déc. 2026
//
// enumerer_N6_translations.c — énumère les 76 038 144 champs unifiés d'ordre 6 (teinte fixe 2, π = échange de 0 et 1, σ = (3, 3), effectifs 12 / 12 / 12)
// et compte leurs classes sous les 36 translations : une grille est comptée si elle est la plus petite de sa classe (clé : six lignes de 12 bits, ordre lexicographique).
// Compilation : gcc -O2 -fopenmp -o enumerer_N6_translations enumerer_N6_translations.c      Usage : ./enumerer_N6_translations
#include <stdio.h>
#include <stdint.h>
#include <stdlib.h>
#define N 6
static uint16_t ROT[4096][6];
static int PAIRS[18][2];
int main(void) {
  for (int v = 0; v < 4096; v++) for (int d = 0; d < 6; d++) ROT[v][d] = (uint16_t)(((v << (2 * d)) | (v >> (12 - 2 * d))) & 4095);
  int np = 0;
  for (int r = 0; r < 3; r++) for (int c = 0; c < 6; c++) { PAIRS[np][0] = r * 6 + c; PAIRS[np][1] = (r + 3) * 6 + (c + 3) % 6; np++; }
  // sous-ensembles de 6 paires de teinte fixe (2)
  static uint32_t subsets[18564]; int ns = 0;
  for (uint32_t s = 0; s < (1u << 18); s++) if (__builtin_popcount(s) == 6) subsets[ns++] = s;
  uint64_t total = 0, classes = 0; uint64_t par_orbite[37] = {0};
  #pragma omp parallel for schedule(dynamic) reduction(+:total,classes)
  for (int si = 0; si < ns; si++) {
    uint32_t s = subsets[si]; int libres[12], nl = 0;
    for (int p = 0; p < 18; p++) if (!(s >> p & 1)) libres[nl++] = p;
    for (uint32_t o = 0; o < 4096; o++) {
      int g[36];
      for (int p = 0; p < 18; p++) if (s >> p & 1) { g[PAIRS[p][0]] = 2; g[PAIRS[p][1]] = 2; }
      for (int k = 0; k < 12; k++) { int p = libres[k]; int b = o >> k & 1; g[PAIRS[p][0]] = b; g[PAIRS[p][1]] = 1 - b; }
      uint16_t rows[6];
      for (int r = 0; r < 6; r++) { int v = 0; for (int c = 0; c < 6; c++) v |= g[r * 6 + c] << (2 * c); rows[r] = (uint16_t)v; }
      total++;
      int minimal = 1;
      for (int dr = 0; dr < 6 && minimal; dr++) for (int dc = 0; dc < 6; dc++) {
        if (!dr && !dc) continue;
        int cmp = 0;
        for (int i = 0; i < 6; i++) { uint16_t cand = ROT[rows[(i + dr) % 6]][dc]; if (cand != rows[i]) { cmp = cand < rows[i] ? -1 : 1; break; } }
        if (cmp < 0) { minimal = 0; break; }
      }
      classes += minimal;
    }
  }
  printf("champs unifiés d'ordre 6 énumérés (teinte fixe 2) : %llu\n", (unsigned long long)total);
  printf("classes sous les 36 translations : %llu\n", (unsigned long long)classes);
  return 0;
}
