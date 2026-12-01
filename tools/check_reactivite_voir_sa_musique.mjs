#!/usr/bin/env node
// © Anibal Edelberto Amiot 2026 — La Livrée d'Hermès
// AGPL v3 / licence commerciale sur demande : voir LICENSE
//
// check_reactivite_voir_sa_musique.mjs — test de non-régression de la réactivité de « Voir sa musique » (prompt 328), SANS navigateur : le moteur
// (assets/musique-chladni-moteur.js) est rejoué sur les sept morceaux du site (tools/voir_sa_musique_simulation.mjs ; ffmpeg décode les MP3).
//
//   1. À 0, −30, −50 et −60 dB (atténuation du morceau), le mode image change de motif au moins N fois en 30 s. N est la MOITIÉ (arrondie à l'entier inférieur)
//      de la valeur mesurée, lue dans data/voir-sa-musique-reactivite.json ; hors tolérance : échec. Deux entrées : « directe » (fichier : gain 1, seuil absolu) et
//      « micro » (gain automatique et seuil relatif au bruit de fond). Sans gain automatique, −60 dB reste figé : c'est mesuré, et c'est ce que le gain corrige.
//   2. Le silence réel reste du silence : un bruit blanc de −90 à −60 dBFS ne change jamais de motif (au plus 2 changements en 30 s sont tolérés).
//   3. Un bruit de fond de 3 s puis un morceau à −60 dB : au moins N changements (le bruit est appris, le morceau passe).
//   4. Les petites fonctions du moteur : réactivité (0,5 = réglages d'origine), limiteur, plafond de changements par seconde, couche continue (valeurs bornées,
//      plafond de luminosité), seuil absolu inchangé.
//
// Usage : node tools/check_reactivite_voir_sa_musique.mjs            vérifie
//         node tools/check_reactivite_voir_sa_musique.mjs --ecrit    remesure et réécrit data/voir-sa-musique-reactivite.json (à relire avant de commiter)
//         node tools/check_reactivite_voir_sa_musique.mjs --essai    un moteur faussé (hystérésis 0,9) doit être refusé
import fs from 'node:fs';
import path from 'node:path';
import * as M from '../assets/musique-chladni-moteur.js';
import { ROOT, SR, MORCEAUX, decoder, simuler, bloc } from './voir_sa_musique_simulation.mjs';

const FICHIER = path.join(ROOT, 'data/voir-sa-musique-reactivite.json');
const NIVEAUX = [0, -30, -50, -60];
const ecrit = process.argv.includes('--ecrit'), essai = process.argv.includes('--essai');
let echecs = 0;
const ko = (m) => { echecs++; console.error(`ÉCHEC ${m}`); };
const moitie = (n) => Math.floor(n / 2);

function bruit(db, secondes, graine = 7) { // un bruit blanc déterministe de puissance `db` dBFS
  const N = Math.round(SR * secondes), x = new Float32Array(N); let s = graine >>> 0;
  for (let i = 0; i < N; i++) { s = (s * 1664525 + 1013904223) >>> 0; x[i] = ((s / 2 ** 32) - 0.5) * 2 * Math.sqrt(3) * Math.pow(10, db / 20); }
  return x;
}
const atténuer = (x, db, depuis = 0) => { const y = Float32Array.from(x), g = Math.pow(10, db / 20); for (let i = depuis; i < y.length; i++) y[i] *= g; return y; };

function mesurer(reglages = {}) {
  const r = { directe: {}, micro: {}, bruit_micro: {}, apres_bruit: null };
  for (const m of MORCEAUX) {
    const x = decoder(m.fichier); r.directe[m.id] = {}; r.micro[m.id] = {};
    for (const n of NIVEAUX) {
      r.directe[m.id][n] = simuler(x, { niveauDb: n, ...reglages }).changements;
      r.micro[m.id][n] = simuler(x, { niveauDb: n, gainAuto: true, ...reglages }).changements;
    }
  }
  for (const db of [-90, -80, -70, -60]) r.bruit_micro[db] = simuler(bruit(db, 30), { gainAuto: true, ...reglages }).changements;
  const j1 = decoder(MORCEAUX[0].fichier), mel = new Float32Array(SR * 30); mel.set(bruit(-90, 3)); mel.set(atténuer(j1.subarray(0, SR * 27), -60), SR * 3);
  r.apres_bruit = simuler(mel, { gainAuto: true, ...reglages }).changements;
  return r;
}

if (ecrit) {
  const r = mesurer();
  const doc = {
    _doc: "Mesures du moteur de « Voir sa musique » rejoué sans navigateur (tools/voir_sa_musique_simulation.mjs ; décodage ffmpeg, analyseur à fenêtre de Blackman comme WebAudio) : nombre de changements de motif en 30 s, mode image, "
      + "à 0, −30, −50 et −60 dB d'atténuation. « directe » : le fichier tel quel (gain 1, seuil absolu 1e-4) ; « micro » : gain automatique et seuil de silence relatif au bruit de fond. "
      + "tools/check_reactivite_voir_sa_musique.mjs exige au moins la moitié (arrondie à l'entier inférieur) de chaque valeur ; « bruit_micro » : changements sur un bruit blanc (silence réel : au plus 2) ; "
      + "« apres_bruit » : 3 s de bruit à −90 dBFS puis j1 à −60 dB. Réécrit par --ecrit ; à relire avant de commiter.",
    niveaux_db: NIVEAUX, directe: r.directe, micro: r.micro, bruit_micro: r.bruit_micro, apres_bruit: r.apres_bruit, bruit_max_tolere: 2,
  };
  fs.writeFileSync(FICHIER, JSON.stringify(doc, null, 1) + '\n');
  console.log(`écrit ${path.relative(ROOT, FICHIER)}`); process.exit(0);
}

const ref = JSON.parse(fs.readFileSync(FICHIER, 'utf8'));
const mes = mesurer(essai ? { hysteresis: 0.9 } : {});
for (const [entree, nom] of [['directe', 'entrée directe'], ['micro', 'micro (gain automatique)']]) {
  for (const m of MORCEAUX) for (const n of NIVEAUX) {
    const mesure = ref[entree][m.id][n], mini = moitie(mesure), obtenu = mes[entree][m.id][n];
    if (obtenu < mini) ko(`${m.id} à ${n} dB, ${nom} : ${obtenu} changements en 30 s, il en faut au moins ${mini} (mesuré : ${mesure})`);
  }
}
if (!essai) {
  // la mesure enregistrée doit être celle d'aujourd'hui, à une marge près (le moteur a pu changer sans que les mesures soient réécrites)
  for (const entree of ['directe', 'micro']) for (const m of MORCEAUX) for (const n of NIVEAUX) if (Math.abs(mes[entree][m.id][n] - ref[entree][m.id][n]) > Math.max(3, 0.1 * ref[entree][m.id][n])) ko(`mesure périmée : ${entree} ${m.id} ${n} dB : ${mes[entree][m.id][n]} aujourd'hui, ${ref[entree][m.id][n]} enregistré (relancer --ecrit, relire)`);
  if (ref.directe[MORCEAUX[0].id]['-60'] !== 0) ko('sans gain automatique, −60 dB devrait rester figé (mesure enregistrée) : la mesure ne correspond plus au constat du prompt 328');
}
for (const db of [-90, -80, -70, -60]) if (mes.bruit_micro[db] > ref.bruit_max_tolere) ko(`le bruit blanc à ${db} dBFS change ${mes.bruit_micro[db]} fois de motif (au plus ${ref.bruit_max_tolere}) : le silence réel n'est plus traité comme du silence`);
if (mes.apres_bruit < moitie(ref.apres_bruit)) ko(`3 s de bruit puis j1 à −60 dB : ${mes.apres_bruit} changements, il en faut au moins ${moitie(ref.apres_bruit)}`);

// ---------- les petites fonctions ----------
if (!essai) {
  const r05 = M.reglagesDeReactivite(0.5);
  if (r05.hysteresis !== 0.07 || r05.tenueMin !== 8 || r05.lissage !== 0.45) ko(`reglagesDeReactivite(0,5) = ${JSON.stringify(r05)} : ce ne sont plus les réglages d'origine (0,07 ; 8 ; 0,45)`);
  const r1 = M.reglagesDeReactivite(1), r0 = M.reglagesDeReactivite(0);
  if (!(r1.hysteresis < r05.hysteresis && r1.tenueMin < r05.tenueMin && r1.lissage > r05.lissage && r0.hysteresis > r05.hysteresis && r0.tenueMin > r05.tenueMin && r0.lissage < r05.lissage)) ko('la réactivité ne va pas dans le bon sens aux deux extrémités');
  if (M.SEUIL_ENERGIE !== 1e-4) ko(`SEUIL_ENERGIE = ${M.SEUIL_ENERGIE} : le plancher absolu du seuil de silence doit rester 1e-4`);
  const b = bloc(), v = new Float64Array(b.NS).fill(1e-5); // norme ≈ 1e-5·√NS, sous le plancher
  if (M.vecteurAudio(v, b, 0) !== null) ko('un son sous SEUIL_ENERGIE doit rester un silence même avec un seuil relatif plus bas');
  const lim = M.creerLimiteur(3); let ok = 0; for (let i = 0; i < 10; i++) if (lim.essayer(i * 0.05)) ok++;
  if (ok !== 3 || !lim.essayer(1.2)) ko(`le limiteur laisse passer ${ok} événements en une seconde (3 attendus) ou ne se libère pas`);
  const pil = M.creerPilote(b, { mode: 'image', hysteresis: 0, tenueMin: 1, fondu: 0, maxChangementsParSeconde: 3 }); let ch = 0;
  for (let i = 0; i < 30; i++) { const w = new Float64Array(b.NS); w[(i * 7) % b.NS] = 1; if (pil.pas({ v: w, t: i * 0.033 }).change) ch++; }
  if (ch > 3) ko(`le pilote à plafond de 3 changements par seconde en a fait ${ch} en 1 s`);
  const cc = M.creerCoucheContinue(); let max = 0, sauts = 0, ant = 0;
  for (let i = 0; i < 600; i++) { const w = new Float64Array(b.NS); for (let k = 0; k < b.NS; k++) w[k] = (1 + Math.sin(i / 5 + k)) * 0.01; const c = cc.pas(w, i * 0.033); max = Math.max(max, c.luminosite); if (c.luminosite > 0.1 && ant <= 0.1) sauts++; ant = c.luminosite; if (!(c.echelle >= 1 && c.echelle <= 1.07) || Math.abs(c.rotation) > 0.07 || c.luminosite < 0 || c.luminosite > 0.2) { ko(`la couche continue sort de ses bornes : ${JSON.stringify(c)}`); break; } }
  if (sauts > Math.ceil(600 * 0.033) * 3) ko(`la couche continue fait ${sauts} impulsions de luminosité en ${(600 * 0.033).toFixed(0)} s (3 par seconde au plus)`);
}

if (essai) {
  if (echecs === 0) { console.error('ÉCHEC --essai : un moteur à hystérésis 0,9 aurait dû être refusé'); process.exit(1); }
  console.log(`OK --essai : le moteur faussé est refusé (${echecs} écarts)`); process.exit(0);
}
if (echecs) { console.error(`${echecs} écart(s).`); process.exit(1); }
console.log(`Réactivité de « Voir sa musique » conforme : ${MORCEAUX.length} morceaux × ${NIVEAUX.length} niveaux × 2 entrées, bruit, limiteur et couche continue.`);
