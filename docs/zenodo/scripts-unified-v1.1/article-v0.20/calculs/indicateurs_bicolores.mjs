#!/usr/bin/env node
// SPDX-License-Identifier: AGPL-3.0-only
// © Anibal Edelberto Amiot — 4 déc. 2026
//
// indicateurs_bicolores.mjs — régénère, sans lire perfect_flags.json ni four_axes_all.json, les grilles candidates (champs unifiés d'ordre 12 invariants par les quatre
// miroirs, a = 11 « entre les cases » et a = 0 « centres de cases » ; 2 368 et 23 296 par teinte fixe) et l'indicateur « parfaite » de chacune ; puis compare, en dernier
// seulement, aux fichiers du dépôt Chladni v2.16 (supplement-quatre-axes/verification/rb).
// Indicateur « parfaite » (définition retrouvée dans read.mjs du même dossier) : la grille est lisible par la règle de lecture binaire (assets/lecture-binaire.js,
// aucun cas indéfini), ses aires de lecture V et M valent chacune 72, et la lecture de la grille décalée de (6, 6) est la lecture inverse (chaque bit complémenté)
// de celle de la grille d'origine.
// Usage : node indicateurs_bicolores.mjs [dossier rb de Chladni v2.16]
import fs from 'node:fs';
import path from 'node:path';
import { lectureBinaire } from '../../article-v0.16/corpus_256/assets/lecture-binaire.js';

const N = 12;
const MIROIRS = (a) => [(r, c) => [r, (a - c + N) % N], (r, c) => [(a - r + N) % N, c], (r, c) => [c, r], (r, c) => [(a - c + N) % N, (a - r + N) % N]];
const LETTRE = ['V', 'M', 'O'];
const TRANSPOSITIONS = [[1, 0, 2], [2, 1, 0], [0, 2, 1]];

function candidats(a) {
  const M = MIROIRS(a), id = (r, c) => r * N + c;
  const classe = Array.from({ length: N * N }, (_, i) => i);
  const racine = (x) => { while (classe[x] !== x) { classe[x] = classe[classe[x]]; x = classe[x]; } return x; };
  for (let r = 0; r < N; r++) for (let c = 0; c < N; c++) for (const m of M) { const [rr, cc] = m(r, c); classe[racine(id(r, c))] = racine(id(rr, cc)); }
  const orbites = new Map();
  for (let i = 0; i < N * N; i++) { const k = racine(i); if (!orbites.has(k)) orbites.set(k, []); orbites.get(k).push(i); }
  const liste = [...orbites.values()], numero = new Map();
  liste.forEach((o, k) => o.forEach((i) => numero.set(i, k)));
  const sig = liste.map((o) => { const i = o[0], r = Math.floor(i / N), c = i % N; return numero.get(id((r + 6) % N, (c + 6) % N)); });
  const sortie = [];
  for (const pi of TRANSPOSITIONS) {
    const fixe = [0, 1, 2].find((t) => pi[t] === t);
    const orbitesFixes = [], paires = [], vu = new Set();
    liste.forEach((_, k) => { if (vu.has(k)) return; vu.add(k); if (sig[k] === k) orbitesFixes.push(k); else { paires.push([k, sig[k]]); vu.add(sig[k]); } });
    const base = [0, 0, 0]; base[fixe] = orbitesFixes.reduce((s, k) => s + liste[k].length, 0);
    if (base[fixe] > 48) continue;
    const tailles = paires.map(([k]) => liste[k].length);
    const choix = [];
    const parcourir = (j, cnt, acc) => {
      if (j === paires.length) { if (cnt[0] === 48 && cnt[1] === 48 && cnt[2] === 48) choix.push(acc.slice()); return; }
      for (let x = 0; x < 3; x++) {
        const c2 = cnt.slice(); c2[x] += tailles[j]; c2[pi[x]] += tailles[j];
        if (Math.max(...c2) > 48) continue;
        acc.push(x); parcourir(j + 1, c2, acc); acc.pop();
      }
    };
    parcourir(0, base, []);
    for (const s of choix) {
      const teinte = new Array(liste.length);
      orbitesFixes.forEach((k) => { teinte[k] = fixe; });
      paires.forEach(([k, k2], j) => { teinte[k] = s[j]; teinte[k2] = pi[s[j]]; });
      const g = Array.from({ length: N }, (_, r) => Array.from({ length: N }, (_, c) => LETTRE[teinte[numero.get(id(r, c))]]));
      sortie.push({ fixe, g });
    }
  }
  return sortie;
}

function bitsDe(g) {
  const { cases, stats } = lectureBinaire(g, 'x');
  const bits = cases.map((k) => {
    if (k.type === 'pleine') return [k.bit, k.bit, k.bit, k.bit];
    if (k.type === 'coupee') { const [p, q] = k.triangles; return k.diagonale === '\\' ? [p.bit, p.bit, q.bit, q.bit] : [p.bit, q.bit, q.bit, p.bit]; }
    return k.triangles.map((t) => t.bit);
  });
  return { bits: bits.map((b) => b.join('')), stats };
}
const complement = (bits) => bits.map((s) => [...s].map((x) => 1 - Number(x)).join(''));
const decale = (g) => g.map((_, r) => g[0].map((__, c) => g[(r + 6) % N][(c + 6) % N]));

function parfaite(g) {
  let lu, ld;
  try { lu = bitsDe(g); } catch { return false; }
  if (Math.abs(lu.stats.aireV - 72) > 1e-9 || Math.abs(lu.stats.aireM - 72) > 1e-9) return false;
  try { ld = bitsDe(decale(g)); } catch { return false; }
  return ld.bits.join() === complement(lu.bits).join();
}

const cle = (g) => g.map((r) => r.join('')).join('/');
const resultats = {};
for (const [a, nom] of [[11, 'between'], [0, 'centre']]) {
  const L = candidats(a);
  const parTeinte = [0, 0, 0], parfTeinte = [0, 0, 0], set = new Set();
  for (const e of L) { parTeinte[e.fixe]++; if (parfaite(e.g)) { parfTeinte[e.fixe]++; set.add(cle(e.g)); } }
  resultats[nom] = { n: L.length, parTeinte, parfaites: set.size, parfTeinte, set };
  console.log(`${nom} : ${L.length} candidats (par teinte fixe 0, 1, 2 : ${parTeinte.join(', ')}) ; parfaites : ${set.size} (par teinte fixe : ${parfTeinte.join(', ')})`);
}
const dossier = process.argv[2];
if (!dossier) { console.log('comparaison : non faite (aucun dossier rb donné)'); process.exit(0); }
// comparaison, en dernier seulement
const d = JSON.parse(fs.readFileSync(path.join(dossier, 'four_axes_all.json'), 'utf8'));
const f = JSON.parse(fs.readFileSync(path.join(dossier, 'perfect_flags.json'), 'utf8'));
let ok = true;
for (const nom of ['between', 'centre']) {
  const depot = new Set(), tous = new Set();
  d[nom].forEach((e, i) => { const k = e.g.join('/'); tous.add(k); if (f[nom][i]) depot.add(k); });
  const mien = resultats[nom].set;
  const mancants = [...depot].filter((k) => !mien.has(k)).length, enPlus = [...mien].filter((k) => !depot.has(k)).length;
  const memesCandidats = tous.size === resultats[nom].n;
  console.log(`${nom} : fichiers du dépôt ${tous.size} candidats, ${depot.size} parfaites ; régénérées ${resultats[nom].n} / ${mien.size} ; absentes de mon calcul ${mancants}, en plus ${enPlus} ; mêmes effectifs de candidats : ${memesCandidats}`);
  if (mancants || enPlus || !memesCandidats) ok = false;
}
console.log(ok ? 'OK : candidats et indicateurs identiques à ceux du dépôt Chladni v2.16' : 'ÉCART : voir ci-dessus');
process.exit(ok ? 0 : 1);
