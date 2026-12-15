// bicolore-aplat.js — La Livrée d'Hermès
// © Anibal Edelberto Amiot 2026 — AGPL v3 / licence commerciale sur demande : anibaledel@gmail.com
//
// Lecture « aplat » d'un motif tricolore à demi-décalage strict : UN bit par case, déduit du corpus tricolore (jamais des triangles de
// lecture-binaire.js). Règle `layer_nearest_offset_order` (rapport « aplat » de décembre 2026, retenue et formulée par l'auteur le
// 15 décembre 2026) :
//   1. V → bit 1, M → bit 0 (comme lecture-binaire.js) ;
//   2. pour une case jaune (O) en (r, c) : les cases non jaunes de MÊME NIVEAU DE CONSTRUCTION, L(q) = L(r, c), où L est le champ
//      `layer_of` de data/referent_360_v3.json (les six niveaux, indépendants de la numérotation du Yi King) ;
//   3. la plus proche au sens de la distance de Manhattan torique ;
//   4. à distance égale, le plus petit décalage (Δr mod 12, Δc mod 12) dans l'ordre lexicographique — la SEULE convention nouvelle de la règle ;
//   5. la case jaune entière prend le bit de cette référence unique.
// Jamais de repli silencieux : une case jaune sans aucune référence de son niveau lève RegleAplatIndefinie en nommant la case et le motif
// (comme lecture-binaire.js). Module sans DOM ni accès disque : l'appelant lui passe `layerOf` (12 × 12 niveaux, 1 à 6).
//
// Rend { bits: Uint8Array(144) (ordre ligne, colonne), refs: pour chaque case jaune, la case de référence [r, c] ou null }.

export const TAILLE = 12;
export class RegleAplatIndefinie extends Error {}

const BIT = { V: 1, M: 0 };

export function aplatDemiDecalage(grille, layerOf, nom = 'motif') {
  const n = TAILLE;
  if (grille.length !== n || grille.some((l) => l.length !== n)) throw new Error(`${nom} : grille de ${n} × ${n} attendue`);
  if (!layerOf || layerOf.length !== n || layerOf.some((l) => l.length !== n)) throw new Error(`${nom} : layerOf de ${n} × ${n} attendu`);
  const bits = new Uint8Array(n * n), refs = [];
  const distTorique = (d) => Math.min(d, n - d);
  for (let r = 0; r < n; r++) {
    for (let c = 0; c < n; c++) {
      const k = grille[r][c];
      if (k === 'V' || k === 'M') { bits[r * n + c] = BIT[k]; continue; }
      if (k !== 'O') throw new Error(`${nom} : case (${r}, ${c}) de classe « ${k} »`);
      let meilleure = null;
      for (let a = 0; a < n; a++) {
        for (let b = 0; b < n; b++) {
          if (grille[a][b] === 'O' || layerOf[a][b] !== layerOf[r][c]) continue;
          const dr = (((a - r) % n) + n) % n, dc = (((b - c) % n) + n) % n; // décalage (Δr mod 12, Δc mod 12)
          const d = distTorique(dr) + distTorique(dc);
          if (!meilleure || d < meilleure.d || (d === meilleure.d && (dr < meilleure.dr || (dr === meilleure.dr && dc < meilleure.dc)))) meilleure = { a, b, d, dr, dc };
        }
      }
      if (!meilleure) throw new RegleAplatIndefinie(`${nom} : case jaune (ligne ${r}, colonne ${c}) — aucune case non jaune du niveau ${layerOf[r][c]} : l'aplat n'est pas défini`);
      bits[r * n + c] = BIT[grille[meilleure.a][meilleure.b]];
      refs.push({ case: [r, c], reference: [meilleure.a, meilleure.b] });
    }
  }
  return { bits, refs };
}
