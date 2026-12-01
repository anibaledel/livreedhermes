#!/usr/bin/env node
// © Anibal Edelberto Amiot 2026 — La Livrée d'Hermès
// AGPL v3 / licence commerciale sur demande : voir LICENSE
//
// mesure_latence_voir_sa_musique.mjs — le délai entre le DÉBUT d'une note et le premier changement que le MOTEUR de « Voir sa musique » décide (prompt 328, mode VJ).
//
// CE QUI EST MESURÉ ET CE QUI NE L'EST PAS. Cette mesure se fait sur le moteur seul, avec ses constantes, sans navigateur : un signal synthétique (silence numérique puis un
// accord de deux modes de la plaque à −20 dBFS, début à t0 connu) traverse les mêmes étapes que la page — l'analyseur de 8 192 points (fenêtre de Blackman, comme WebAudio),
// l'analyseur de 2 048 points du détecteur d'attaques, le lissage, le pilote — au pas de 33 ms. Le délai rendu est celui de l'ANALYSE : l'instant de la fin de la fenêtre où
// le premier changement est décidé, moins t0. Y manquent : la latence d'entrée de la carte son et du navigateur (de 10 à plus de 100 ms selon l'appareil, non mesurable ici)
// et la latence d'affichage : on ajoute UNE image d'écran (16,7 ms à 60 Hz) entre la décision et le premier pixel qui change (le fondu part alors de zéro). Le chiffre
// « jusqu'au premier pixel » est donc une estimation haute de l'algorithme, pas une mesure du navigateur ; pour celle-ci il faut un navigateur et un signal réel (hors de
// portée ici). Un mesurage de bout en bout resterait à faire sur l'appareil visé.
//
// Usage : node tools/mesure_latence_voir_sa_musique.mjs [--json]
import path from 'node:path';
import { fileURLToPath } from 'node:url';
import * as M from '../assets/musique-chladni-moteur.js';
import { CONFIG } from '../assets/musique-chladni-config.js';
import { SR, PAS, bloc, spectreDb } from './voir_sa_musique_simulation.mjs';

const HOP = Math.round(SR * PAS), IMAGE_ECRAN = 1 / 60, T0 = 1.5, DUREE = 4;
function signal() { // silence numérique (des zéros : un bruit fait annoncer des attaques avant la note, et l'intervalle minimal masque alors la vraie), puis deux modes de la plaque à −20 dBFS à partir de T0
  const b = bloc(), N = Math.round(SR * DUREE), x = new Float32Array(N), f1 = M.frequenceSelonLoi(b.shells[2], { fref: b.fref }), f2 = M.frequenceSelonLoi(b.shells[7], { fref: b.fref });
  for (let i = 0; i < N; i++) { const t = i / SR; x[i] = t >= T0 ? 0.1 * (Math.sin(2 * Math.PI * f1 * t) + Math.sin(2 * Math.PI * f2 * t)) / 2 : 0; }
  return x;
}
/** Rejoue le moteur ; rend les instants (analyse) du premier changement de motif, de la première attaque et du premier mouvement de la couche continue. */
function mesurer(reglages) {
  const b = bloc(), x = signal(), C = CONFIG.moteur, R = { intervalleMin: C.intervalleMinSecondes, hysteresis: C.hysteresis, tenueMin: C.tenueMinImages, fondu: C.fonduSecondes, lissage: C.lissage, mode: 'image', ...reglages };
  const pilote = M.creerPilote(b, { mode: R.mode, hysteresis: R.hysteresis, tenueMin: R.tenueMin, fondu: R.fondu }), det = M.creerDetecteurAttaques({ sigma: C.seuilAttaques, intervalleMin: R.intervalleMin }), couche = M.creerCoucheContinue();
  const lisse = new Float64Array(b.NS); let t = 0, changement = null, attaque = null, couchePremier = null, avant = null;
  for (let s = 0; s + 8192 <= x.length; s += HOP) {
    const f8 = spectreDb(x, s, 8192), f2 = spectreDb(x, s + 8192 - 2048, 2048), fin = (s + 8192) / SR; // instant (signal) de la fin de la fenêtre analysée
    const brut = M.bandesDuSon(f8, SR, { fref: b.fref, pente: true, shells: b.shells, loi: 'racine' });
    for (let k = 0; k < lisse.length; k++) lisse[k] = (1 - R.lissage) * lisse[k] + R.lissage * brut[k];
    t += PAS; const a = det.traiter(f2, SR, t).attaque, r = pilote.pas({ v: lisse, attaque: a, t }), cc = couche.pas(lisse, t);
    if (fin >= T0 && a && attaque === null) attaque = fin - T0;
    if (fin >= T0 && r.change && changement === null) changement = fin - T0;
    if (fin < T0) avant = cc; else if (couchePremier === null && avant && (Math.abs(cc.echelle - avant.echelle) > 0.002 || cc.luminosite > 0.01)) couchePremier = fin - T0;
  }
  return { changement, attaque, couche: couchePremier };
}
const V = M.REGLAGES_VJ;
const cas = [
  ['image, réglages du site', mesurer({})],
  ['rythme (à chaque attaque), réglages du site', mesurer({ mode: 'rythme' })],
  ['image, mode VJ', mesurer({ hysteresis: V.hysteresis, tenueMin: V.tenueMin, fondu: V.fondu, lissage: V.lissage })],
  ['rythme, mode VJ', mesurer({ mode: 'rythme', intervalleMin: V.intervalleMin, hysteresis: V.hysteresis, tenueMin: V.tenueMin, fondu: V.fondu, lissage: V.lissage })],
];
const ms = (v) => (v === null ? 'jamais' : `${Math.round(v * 1000)} ms`);
if (process.argv.includes('--json')) console.log(JSON.stringify(cas.map(([nom, r]) => ({ nom, ...r })), null, 1));
else {
  console.log(`Début de la note à ${T0} s ; accord de deux modes à −20 dBFS ; délai de l'ANALYSE (moteur seul) puis estimation jusqu'au premier pixel (+1 image d'écran à 60 Hz = ${Math.round(IMAGE_ECRAN * 1000)} ms)`);
  for (const [nom, r] of cas) console.log(`${nom.padEnd(44)} changement de motif ${ms(r.changement).padEnd(9)} (premier pixel ≈ ${r.changement === null ? '—' : ms(r.changement + IMAGE_ECRAN)}) ; attaque annoncée ${ms(r.attaque).padEnd(9)} ; couche continue ${ms(r.couche)}`);
  console.log('Objectif du prompt 328 : premier pixel sous 100 ms. Latence d\'entrée de la carte son et du navigateur : non mesurée ici.');
}
