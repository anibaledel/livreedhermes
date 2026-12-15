#!/usr/bin/env node
// © Anibal Edelberto Amiot 2026 — La Livrée d'Hermès
// AGPL v3 / licence commerciale sur demande : anibaledel@gmail.com
//
// check_aplat_demi_decalage.mjs — la règle d'aplat `layer_nearest_offset_order` (assets/bicolore-aplat.js) sur les 256 grilles de data/corpus-256.json :
//   - les bits sont EXACTEMENT ceux de data/aplat-demi-decalage-reference.json (extrait du rapport indépendant, Python), grille par grille ;
//   - aucune case indéfinie ; l'inversion par le décalage (6,6) tient partout (b(σp) = 1 − b(p)) ; 72 cases à 1 par grille ; 256 sorties distinctes ;
//   - les cases V et M gardent leur bit (V = 1, M = 0) ;
//   - les SVG de la galerie (assets/galerie-bicolore-demi-decalage/<id>-aplat.svg) existent.
import { readFileSync, existsSync } from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';
import { aplatDemiDecalage } from '../assets/bicolore-aplat.js';
const ROOT = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..');
const lire = (r) => JSON.parse(readFileSync(path.join(ROOT, r), 'utf8'));
const corpus = lire('data/corpus-256.json'), ref = lire('data/aplat-demi-decalage-reference.json'), layerOf = lire('data/referent_360_v3.json').layer_of;
let echecs = 0; const ko = (m) => { echecs++; console.error(`ÉCHEC ${m}`); };
if (corpus.entrees.length !== 256 || ref.grilles.length !== 256) ko('256 grilles attendues');
const refParId = new Map(ref.grilles.map((g) => [g.id, g.bits]));
const sorties = new Set(); let egales = 0, inverse = 0, equilibrees = 0, gardent = 0;
for (const e of corpus.entrees) {
  let b;
  try { b = aplatDemiDecalage(e.tricolore, layerOf, e.id).bits; } catch (x) { ko(x.message); continue; }
  const attendu = refParId.get(e.id);
  if (attendu && attendu.join('') === Array.from({ length: 12 }, (_, r) => Array.from(b.slice(r * 12, r * 12 + 12)).join('')).join('')) egales++; else ko(`${e.id} : bits ≠ référence`);
  let inv = true; for (let r = 0; r < 12; r++) for (let c = 0; c < 12; c++) if (b[((r + 6) % 12) * 12 + (c + 6) % 12] !== 1 - b[r * 12 + c]) inv = false;
  if (inv) inverse++; else ko(`${e.id} : l'inversion par (6,6) ne tient pas`);
  if (b.reduce((s, x) => s + x, 0) === 72) equilibrees++; else ko(`${e.id} : pas 72 cases à 1`);
  if (e.tricolore.every((l, r) => [...l].every((k, c) => k === 'O' || b[r * 12 + c] === (k === 'V' ? 1 : 0)))) gardent++; else ko(`${e.id} : une case V ou M a changé de bit`);
  sorties.add(Array.from(b).join(''));
  if (!existsSync(path.join(ROOT, `assets/galerie-bicolore-demi-decalage/${e.id}-aplat.svg`))) ko(`${e.id} : SVG d'aplat absent`);
}
if (sorties.size !== 256) ko(`${sorties.size} sorties distinctes, 256 attendues`);
console.log(`${echecs ? 'ÉCHEC' : 'OK   '} aplat demi-décalage : ${egales}/256 grilles égales à la référence, inversion (6,6) ${inverse}/256, 72/72 ${equilibrees}/256, V et M inchangés ${gardent}/256, ${sorties.size} sorties distinctes`);
process.exit(echecs ? 1 : 0);
